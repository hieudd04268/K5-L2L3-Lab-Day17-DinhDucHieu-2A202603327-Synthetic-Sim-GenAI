# Ảnh sinh bằng AI

- Model / công cụ: **Pollinations.ai** (API sinh ảnh miễn phí, model `flux`), ảnh 960×540, seed cố định cho từng ảnh để sinh lại được. Sinh bằng [scripts/gen_ai_images.py](../scripts/gen_ai_images.py), chạy trên **GitHub Actions** (nhánh `ai-images-v2`) để không phụ thuộc máy cá nhân; API có giới hạn tốc độ nên script đợi 20 s giữa các ảnh và tự thử lại khi bị chặn. Ban đầu thử Stable Diffusion 1.5 chạy local (RTX 3050 Ti 4 GB) và trên Colab nhưng không được: mạng tải model 2 GB quá chậm (~0.04 MB/s), Colab không kết nối được GPU T4. Gán nhãn tự động bằng **YOLO11x** (COCO, chạy local) qua [scripts/auto_label_ai.py](../scripts/auto_label_ai.py), rồi rà/sửa tay trong `out/label_ai.html`.
- Prompt (ghi các prompt đã dùng): lượt đầu dùng nguyên prompt ngắn gợi ý trong SCENARIO.md, ảnh ra chung chung, ít đúng kịch bản. Lượt này viết **prompt chi tiết theo bối cảnh Việt Nam**, mỗi nhóm 2 biến thể (ảnh lẻ dùng biến thể 1, ảnh chẵn biến thể 2), cùng một hậu tố góc camera: `Dashcam photo at driver eye level looking down the lane, no dashboard visible, realistic photo, natural colors, correct anatomy`. Seed = 3000 + 100·nhóm + số thứ tự. Prompt đầy đủ nằm trong `PROMPTS` của script.

  | Nhóm | Biến thể 1 (tóm tắt) | Biến thể 2 (tóm tắt) | Ảnh giữ ← ảnh sinh (seed) |
  |---|---|---|---|
  | G1 | Phố dân cư Hà Nội ban ngày, xe buýt trắng-xanh đỗ lề phải ~10 m, học sinh áo trắng quần xanh đeo cặp bước ra từ đầu xe buýt | Phố nhỏ TP.HCM buổi chiều, xe buýt vàng dừng ở trạm, trẻ nhỏ chạy ra từ đuôi xe, bị xe che một phần | g1_01…06 ← 3101, 3102, 3103, 3105, 3106, 3108 |
  | G2 | Phố Hà Nội đêm mưa to, người mặc áo mưa nhựa băng qua vạch kẻ trước xe, đường ướt phản chiếu | Đường lớn đêm mưa như trút, hai người cầm ô băng qua giữa các xe, xe buýt làn bên, chói đèn pha | g2_01…06 ← 3201, 3203, 3204, 3205, 3207, 3208 |
  | G3 | Ngõ phố cổ Hà Nội ban ngày, ô tô đỗ hai bên, nhiều người đi bộ, gánh hàng rong, xe máy | Hẻm Sài Gòn, ô tô trắng và taxi đỗ bên trái, mẹ dắt con và ông cụ bên phải, xe máy đỗ trước nhà | g3_01…06 ← 3301, 3303, 3304, 3305, 3306, 3307 |
  | G4 | Đường ngoại ô miền Bắc sương mù dày buổi sáng, xe buýt và 2 ô tô phía trước, người đứng lề đường | Đường phố lúc hoàng hôn ngược sáng, xe buýt và ô tô thành bóng đen, người đứng lề | g4_01…06 ← 3401, 3402, 3403, 3404, 3405, 3407 |
  | G5 | Giờ tan tầm TP.HCM buổi tối, xe máy dày đặc, xe buýt làn bên, ô tô phía trước, người chờ và băng qua góc phố | Ngã tư Hà Nội giờ cao điểm chiều muộn, xe buýt rẽ, taxi, hàng trăm xe máy, người qua vạch kẻ | g5_01…06 ← 3501, 3502, 3504, 3505, 3507, 3508 |

- Số ảnh sinh ra: **40** (8 ảnh/nhóm). Số ảnh giữ lại: **30** (6 ảnh/nhóm). **Đã loại 10 ảnh:**
  - G1 seed 3104: đứa trẻ và xe đạp dính vào nhau, dáng người méo.
  - G1 seed 3107: phố trống, không có người lẫn xe – không có gì để gán nhãn.
  - G2 seed 3202: trên mặt đường có các khối đen méo mó không rõ là vật gì, không có người.
  - G2 seed 3206: thấy táp-lô của xe ghi hình chiếm đáy ảnh (prompt đã yêu cầu không có).
  - G3 seed 3302: một "người/xe máy" trắng biến dạng thành khối mờ bên lề.
  - G3 seed 3308: gần như không có vật, chỉ vài xe máy rất nhỏ ở xa.
  - G4 seed 3406: ngược sáng quá gắt, xe và người chỉ còn bóng đen nhòe, không gán nhãn được.
  - G4 seed 3408: ảnh có viền đen như ảnh chụp lại một bức ảnh, góc nhìn từ trên cao.
  - G5 seed 3503: phần lớn khung là yên xe/người méo ở tiền cảnh, đám đông biến dạng.
  - G5 seed 3506: táp-lô và nắp capô bị trộn thành một khối lạ chiếm nửa dưới ảnh.
- Lỗi thường gặp ở ảnh AI:
  - **Prompt chi tiết hơn vẫn không ép được nội dung chính:** G1 – **không ảnh nào có xe buýt**, cũng không có cảnh trẻ em bước ra từ sau xe; chỉ có trẻ đi xe đạp hoặc người đi bộ giữa đường. G4 chỉ 4/6 ảnh có xe buýt và **không ảnh nào có người đứng lề đường**. G2 chỉ 1 ảnh có xe buýt dù biến thể 2 yêu cầu. Đây đúng là những chi tiết quan trọng nhất của kịch bản S-01.
  - **Góc nhìn chưa ổn định:** dù đã ghi `no dashboard visible`, vẫn có ảnh lộ táp-lô (loại), và G5 nhiều ảnh nhìn từ **trên xe máy** (thấy tay lái, mũ bảo hiểm người đi cạnh) chứ không phải dashcam ô tô.
  - **Méo hình:** người dính vào xe đạp/xe máy, xe máy đỗ bên lề biến dạng thành khối kim loại lạ (G3), đám đông mờ, chữ trên biển hiệu và biển số vô nghĩa.
  - **Thật hơn lượt đầu:** bối cảnh đã ra Việt Nam rõ hơn (nhà ống, ban công, dây điện chằng chịt, xe máy đỗ trên vỉa hè, ngõ phố cổ), mưa đêm và sương mù rất thuyết phục. Tuy vậy xe máy chạy trên đường vẫn ít hơn thực tế.
  - Ảnh vẫn có logo "pollinations.ai" ở góc dưới phải (bản miễn phí bỏ qua `nologo`). Logo không che vật cần gán nhãn; script gán nhãn bỏ qua vùng này.
  - **Khi gán nhãn tự động:** kết quả 104 box (58 car, 41 person, 5 bus), 11 box `occluded`, 3 box `truncated`. Lỗi cần sửa tay:
    - **g1_03:** thừa một box `car` chồng lên cạnh xe đỗ.
    - **g2_02:** bỏ sót xe van vàng ngay trước mặt (cần thêm `car`).
    - **g4_04:** xe van được gán là `bus`.
    - **g5_01:** tay/tay lái của chính người ghi hình bị gán là `person`.
    - **g5_04:** một box `person` nằm trên biển hiệu; một box gộp hai người đi xe máy.
    - **Bỏ sót nhiều người nhỏ** trong đám đông và người đi xe máy ở xa (G3, g5_02, g5_05, g5_06).
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn:**
    - Trông **thật** hơn: ánh sáng, phản chiếu đường ướt về đêm (G2), sương mù (G4), ngược sáng hoàng hôn tự nhiên; CARLA thì mưa gần như không thấy.
    - **Đa dạng** hơn nhiều: mỗi ảnh một cảnh, nhiều kiểu người, xe, phố; CARLA cả 30 ảnh cùng một xe buýt, một người áo kaki, cùng bố cục.
    - **Đúng bối cảnh Việt Nam** hơn: nhà ống, ngõ phố cổ, xe máy, áo mưa nhựa – CARLA chỉ có thành phố kiểu phương Tây.
    - Có những bối cảnh CARLA không có: phố đông giờ tan tầm (G5), ngõ hẹp nhiều người (G3), sương mù dày (G4).
    - Rẻ: không cần GPU hay dựng mô phỏng, chạy trên GitHub Actions miễn phí.
  - **Kém:**
    - **Không có nhãn sẵn:** CARLA cho box, mask, visibility chính xác đến từng pixel; ảnh AI phải gán bằng model rồi sửa tay, vẫn có sai sót và không có visibility thật.
    - **Không điều khiển được kịch bản:** dù prompt mô tả rất cụ thể (xe buýt đỗ lề phải 10 m, trẻ bước ra từ đầu xe), model vẫn bỏ qua xe buýt ở cả 8 ảnh G1. CARLA đặt đúng vị trí và lặp lại theo seed.
    - **Lỗi hình học, vật lý:** người/xe méo, chữ vô nghĩa, góc camera không cố định → có thể dạy sai model nếu không lọc kỹ; phải loại 10/40 ảnh (25%).
    - **Chậm vì giới hạn tốc độ** của API miễn phí: 40 ảnh mất khoảng 2 giờ.
    - Ca hiếm, nguy hiểm (trẻ em lao ra từ sau xe buýt) là thứ AI sinh kém nhất, trong khi đó lại là mục tiêu chính của S-01.
  - **Kết luận:** dùng CARLA cho ca hiếm cần nhãn chính xác và điều khiển được vị trí; dùng ảnh AI để tăng đa dạng ngoại cảnh (thời tiết, bối cảnh Việt Nam, đông đúc), nhưng phải lọc và sửa nhãn kỹ.
