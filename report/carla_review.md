# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Đêm, đèn đường, mặt đường hơi ướt nhưng không thấy hạt mưa. Xe buýt nằm ngang đường, cách khoảng 10 m, đúng S-01. Người đi bộ (áo kaki) đi trước thân xe, nhìn rõ toàn thân. Nhà gạch đỏ bên trái, nhà trắng bên phải. Không có xe con phía trước như kịch bản yêu cầu.
- Nhận xét nhãn: Box bus và person sát vật; box bus tính cả gương chiếu hậu bên phải nên rộng hơn thân xe vài pixel, chấp nhận được. Mask person khớp dáng người. Có 14 instance (car/person) `bbox = null`, visibility 0 → phải lọc khỏi tập huấn luyện.
- Cần cải thiện kịch bản: Tăng mưa (precipitation 42 → 70–80) và bật hạt mưa/giọt trên ống kính để mưa thấy được; đặt thêm 1 xe con dừng trước ego theo đúng kịch bản.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, cây thông che phần nóc phía đuôi xe buýt, tường đá bên phải. Đuôi xe buýt đè lên lề đường trái, đầu xe gần sát tường → vị trí đặt xe không tự nhiên. Người đi bộ đứng sát bánh trước, nhìn rõ. Mặt đường có phản chiếu nhẹ, không thấy hạt mưa.
- Nhận xét nhãn: Bus v=0.94 hợp lý do tán cây che; mask đã trừ phần lá. Box person sát. 39 instance bị che hoàn toàn (trong đó 10 người khuất sau xe buýt) đều `null` → lọc.
- Cần cải thiện kịch bản: Kiểm tra va chạm khi spawn xe buýt (không cho đè lề/tường); giữ ảnh này làm ca che khuất nhẹ bởi cây nhưng nên có người khuất sau xe buýt lộ một phần thay vì che 100%.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng, nhiều cột đèn, đèn giao thông phía xa. Xe buýt ngang đường, người đi giữa hai bánh xe. Ảnh khá sạch, đúng S-01 nhưng sương/mưa gần như không thấy, đường khô ở xa.
- Nhận xét nhãn: Box bus và person sát; person v=0.999 đúng (không bị che). Chỉ 5 instance ẩn, ổn.
- Cần cải thiện kịch bản: Bổ sung hiệu ứng mưa rõ (vệt mưa, vũng nước) và thêm xe cộ ở ngã tư; hiện ngã tư trống bất thường so với mật độ 40 xe.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đêm, gốc cây lớn ở tiền cảnh bên trái che đuôi xe buýt. Người đi bộ đứng sát gốc cây, cạnh bánh sau, trong vùng tối nên khó thấy. Một xe con màu đỏ chạy ở phía xa bên phải. Đây là ca khó tốt.
- Nhận xét nhãn: Bus v=0.93 đúng do thân cây che. Person v=1 đúng (người đứng trước cây). Car #16 box sát. Chữ nhãn person đè lên nhau trên overlay nhưng dữ liệu đúng. 34 instance null → lọc.
- Cần cải thiện kịch bản: Giữ làm ca che khuất + thiếu sáng. Nên thêm biến thể người đã bước ra khỏi gốc cây một nửa để có chuỗi visibility 0.3–0.7.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt quá gần (box rộng 713 px, gần 75% khung), đuôi xe sát mép trái. Bánh trước xe buýt leo lên vỉa hè gạch đỏ có chậu hoa → không thật. Người đi bộ trước thân xe. Không thấy mưa.
- Nhận xét nhãn: Bus, person sát. Car #4 chỉ thấy dải 77×5 px dưới gầm xe buýt, v=0.012 → nên lọc (quá mỏng, gây nhiễu). 9 instance null → lọc.
- Cần cải thiện kịch bản: Giữ khoảng cách xe buýt 10–12 m như kịch bản (ở đây chỉ ~7 m); thêm kiểm tra không spawn trên vỉa hè.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư, nhà mái đỏ, tường rào bên trái. Xe buýt ngang đường, người đi bộ trước nửa đầu xe. Ánh sáng đều, mặt đường tối và khô, không thấy mưa.
- Nhận xét nhãn: Box bus và person sát, person v=1 đúng. 10 instance null → lọc. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Ảnh rất giống 01, 03, 09 (cùng bố cục); nên đổi góc xe buýt (chéo 20–40°) để tăng đa dạng.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Tòa nhà gạch đỏ bên phải, xe Tesla xanh đậu bên trái. Có ánh đèn đỏ phản chiếu trên mặt đường (ướt), cảnh khá thật. Người đi bộ trước bánh trước xe buýt.
- Nhận xét nhãn: Car #12 (Tesla) box sát, v=0.94. Car #7 chỉ thấy dải 82×18 px dưới gầm xe buýt, v=0.18 → nên lọc hoặc gắn cờ "ignore". Bus và person sát.
- Cần cải thiện kịch bản: Ảnh tốt về mặt đường ướt; nên lấy cấu hình ánh sáng/vũng nước của ảnh này làm chuẩn cho các frame khác.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Trong hầm/gầm cầu, đèn huỳnh quang rất sáng, tường gạch trắng → không phải "đêm mưa" như S-01. Đuôi xe buýt cắm vào cột bê tông bên trái (không thật). Sàn hầm có phản chiếu ướt dù không có mưa trong hầm.
- Nhận xét nhãn: Person box sát, v=1 đúng. Car #2 chỉ 38×9 px, v=0.03 → lọc. Bus v=0.99 nhưng box đè cả phần dính vào cột.
- Cần cải thiện kịch bản: Hoặc loại frame này khỏi lô "đêm mưa", hoặc tách thành nhóm "trong hầm" riêng; tắt hiệu ứng mặt đường ướt khi ở trong hầm; kiểm tra va chạm khi spawn.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Xe buýt hơi chéo, đầu xe sát tòa nhà trắng bên phải. Người đi bộ bước qua gần bánh trước. Đường ướt nhẹ ở phía xa, không thấy hạt mưa. Không có xe khác.
- Nhận xét nhãn: Box bus, person sát. 6 instance null → lọc.
- Cần cải thiện kịch bản: Thêm xe con phía trước ego và xe ngược chiều; tăng mưa.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong khu ngoại ô, có cỏ và cây. Người đi bộ ngay trước bánh sau, áo kaki gần trùng màu với vùng tối dưới gầm nên khó tách. Đường khô, không có mưa.
- Nhận xét nhãn: Person v=1 đúng (đứng trước xe). Box sát. Chỉ 3 instance null.
- Cần cải thiện kịch bản: Mật độ quá thấp (gần như không có xe/người khác); bổ sung NPC để đạt mật độ 40 xe/20 người.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Tường gạch, cây lá vàng, mặt đường có phản chiếu ánh đèn khá rõ (ướt). Người đi bộ trước nửa đầu xe buýt. Cảnh trống, không có xe khác.
- Nhận xét nhãn: Box bus, person sát, v hợp lý. Chỉ 1 instance null.
- Cần cải thiện kịch bản: Thêm người đi bộ khác loại (trẻ em, người cầm ô) để đa dạng; hiện chỉ có một mẫu người.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt rất gần (box 680×302), đuôi xe gần mép trái. Người đi bộ trước bánh sau. Tòa chung cư bên phải. Đường có sương nhẹ, không thấy mưa.
- Nhận xét nhãn: Box sát. 34 instance null (13 người khuất sau xe buýt) → lọc.
- Cần cải thiện kịch bản: Có 13 người sau xe buýt nhưng không ai lộ ra; nên spawn người đi dọc theo xe buýt để có frame người ló ra một phần ở đầu/đuôi xe.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đèn tường rất chói bên phải gây lóa. Đầu xe buýt gần chạm tường đá. Người đi bộ trước bánh trước. Có một xe con bị xe buýt che phần lớn ở mép trái. Mặt đường ướt có phản chiếu.
- Nhận xét nhãn: Car #17 (23×29 px, v=0.27) đúng là có xe lộ ra ở mép trái → giữ được nhưng gần ngưỡng 20 px. Car #2 dải 80×6 px dưới gầm, v=0.03 → lọc.
- Cần cải thiện kịch bản: Giữ ca lóa sáng này; giảm vị trí đặt xe sát tường để tránh vật thể đè nhau.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Xe thể thao đỏ đậu bên phải phía sau xe buýt, cột đèn bên trái. Người đi bộ trước nửa sau xe buýt. Đường khô, không thấy mưa.
- Nhận xét nhãn: Car #14 box chạm mép phải ảnh (779+181=960) → xe bị cắt ở biên nhưng v=0.97, tức visibility không tính phần ra ngoài khung; nên thêm cờ `truncated`. Bus, person sát.
- Cần cải thiện kịch bản: Ghi thêm trường truncation khi xuất nhãn; tăng mưa.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Người đi bộ đứng sát đầu xe buýt, chuẩn bị bước ra làn ego — đúng tình huống nguy hiểm của S-01. Đầu xe buýt gần chạm tường đá. Mặt đường có phản chiếu ướt.
- Nhận xét nhãn: Person box sát, v=0.999. Bus v=0.98. 41 instance null (11 người sau xe buýt) → lọc.
- Cần cải thiện kịch bản: Frame tốt; nên sinh chuỗi liên tiếp vài frame người từ đầu xe bước ra để có nhiều mức visibility.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có thêm một người khác (nữ, áo xanh) đứng trên vỉa hè bên phải — là ảnh duy nhất cho người mẫu khác ngoài người áo kaki. Đầu xe buýt lấn lên vỉa hè/bụi cây. Ghế đá, thùng rác, khá thật.
- Nhận xét nhãn: Cả person #3 và person #7 có box sát, v=1. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tăng đa dạng người đi bộ (blueprint khác nhau) cho mọi frame; tránh spawn xe buýt lên vỉa hè.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt gần, hơi chéo. Người đi bộ ở đuôi xe, cạnh bánh sau. Tường gạch bên phải. Mặt đường có phản chiếu ướt.
- Nhận xét nhãn: Box bus, person sát. Chỉ 1 instance null.
- Cần cải thiện kịch bản: Người đi bộ nên bước ra từ sau đuôi xe (một phần bị che) thay vì đứng hẳn phía trước.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt rất gần (box 726 px). Hàng rào gỗ và bụi cây bên phải, vạch mũi tên rẽ trên đường. Người đi bộ giữa hai bánh. Không có mưa.
- Nhận xét nhãn: Box sát. 26 instance null (12 người) → lọc.
- Cần cải thiện kịch bản: Giữ khoảng cách 10–12 m; ảnh này gần hơn kịch bản.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn giao thông, nhà gạch có đèn cửa sổ. Người đi bộ đi giữa thân xe, dáng nghiêng nên box hẹp. Đường khô, không thấy mưa, ngã tư trống.
- Nhận xét nhãn: Person box 27×126 px hẹp nhưng đúng vì người quay nghiêng. Bus sát.
- Cần cải thiện kịch bản: Thêm xe chờ đèn ở ngã tư; tăng mưa.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới đường ray trên cao, cột bê tông sau đầu xe buýt. Người đi bộ trước bánh trước. Mặt đường có phản chiếu, tán sáng từ đèn phía trên làm sáng mất cảm giác đêm mưa.
- Nhận xét nhãn: Box bus, person sát. 14 instance null.
- Cần cải thiện kịch bản: Cảnh gầm cầu nhiều trong lô (08, 20, 22, 23, 24, 26) → cân đối lại vị trí spawn để có nhiều cảnh trời mở hơn.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Xe Tesla đen bị đuôi xe buýt che một phần bên trái. Người đi bộ trước bánh sau. Cột điện bên phải, mặt đường ướt.
- Nhận xét nhãn: Car #4 v=0.58 box sát phần nhìn thấy → giữ. Car #2 chỉ 6×2 px, v=0.001 → chắc chắn lọc (nhiễu). Person box sát.
- Cần cải thiện kịch bản: Tốt cho ca xe bị che một phần; thêm ngưỡng lọc tự động `visibility < 0.1` hoặc box < 20 px.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm, cột lớn ở tiền cảnh bên trái che đuôi xe buýt. Đèn huỳnh quang, tường trắng, không phải đêm mưa ngoài trời. Đuôi xe buýt có vẻ cắm vào cột.
- Nhận xét nhãn: Bus v=0.86 hợp lý do cột che. Person sát, v=1.
- Cần cải thiện kịch bản: Tách hoặc loại các frame trong hầm khỏi S-01; kiểm tra va chạm để xe buýt không đè lên cột.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới cầu, ghế đá và bụi cây bên trái, nhà kính xanh bên phải. Đầu xe buýt lấn lên vỉa hè. Người đi bộ giữa thân xe. Mặt đường rất sáng, phản chiếu mạnh.
- Nhận xét nhãn: Box bus, person sát; chỉ 1 instance null.
- Cần cải thiện kịch bản: Giảm cường độ đèn hoặc tăng mây/sương để giống chập tối mưa hơn.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trong hầm, cột bê tông ở tiền cảnh che giữa thân xe buýt. Người đi bộ đứng trước chân cột, trong bóng tối, gần như không thấy bằng mắt. Ca khó nhất lô.
- Nhận xét nhãn: Bus v=0.66 đúng; mask bị tách làm hai phần nhưng box vẫn bao cả cột (box không phản ánh phần bị che). Person v=1.0 đúng về hình học nhưng gần như không nhìn thấy do tối → nên gắn cờ "low-light/hard" thay vì coi như mẫu dễ.
- Cần cải thiện kịch bản: Giữ làm ca khó; thêm trường độ sáng/độ tương phản vật để lọc hoặc trọng số khi huấn luyện.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Tối nhất lô, có vạch qua đường ngay trước ego — đúng nhất với "người băng qua đường". Xe đỏ bị che một nửa sau đầu xe buýt. Người đi bộ ngược sáng, tối.
- Nhận xét nhãn: Car #6 v=0.46 box sát → giữ. Car #2 chỉ 3×3 px, v=0.002 → lọc. Person box sát.
- Cần cải thiện kịch bản: Nên đặt xe buýt gần vạch qua đường như frame này cho nhiều frame hơn; đây là ảnh đúng kịch bản nhất.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường ray trên cao, đèn vàng sáng phía xa. Xe buýt gần, người đi bộ trước bánh trước. Mặt đường sáng, phản chiếu nhẹ.
- Nhận xét nhãn: Car #4 box 9×4 px ở rất xa bên trái, v=1 → dưới ngưỡng 20 px, nên lọc. Bus, person sát.
- Cần cải thiện kịch bản: Thêm ngưỡng kích thước tối thiểu khi xuất nhãn; tăng mưa và giảm độ sáng.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối, tòa nhà ở tiền cảnh bên trái che đuôi xe buýt. Người đi bộ đứng ở mép tòa nhà, trong bóng tối, chỉ thấy lờ mờ nhờ đèn xe ego. Đúng ý tưởng ca nguy hiểm.
- Nhận xét nhãn: Bus v=0.80 đúng. Person v=1 nhưng thực tế gần như không thấy vì tối → gắn cờ khó. Box sát.
- Cần cải thiện kịch bản: Giữ ảnh; sinh thêm vài frame cùng vị trí với ánh sáng tốt hơn để so sánh.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Người đi bộ chính đứng sát đầu xe buýt; có thêm người áo kẻ caro đứng trên vỉa hè phải. Tòa chung cư, đèn đường. Mặt đường ướt nhẹ.
- Nhận xét nhãn: Person #3 và person #29 đều có box sát, v≈1. 35 instance null → lọc.
- Cần cải thiện kịch bản: Tốt về đa dạng người; nên có thêm người cầm ô / mặc áo mưa cho đúng bối cảnh mưa.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư, cột đèn giao thông ngay trước đầu xe buýt. Người đi bộ trước bánh sau. Đường khô ở tiền cảnh, có sương nhẹ.
- Nhận xét nhãn: Cột đèn che một phần đầu xe nhưng bus v=0.98 hợp lý (cột mảnh). Box sát.
- Cần cải thiện kịch bản: Tăng mưa và xe cộ ở ngã tư.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đầu xe buýt cắm vào tường đá bên phải (không thật), đèn tường chói. Người đi bộ trước bánh trước. Mặt đường ướt có vệt phản chiếu đỏ.
- Nhận xét nhãn: Car #2 dải 81×11 px dưới gầm xe buýt, v=0.09 → lọc. Bus, person sát.
- Cần cải thiện kịch bản: Kiểm tra va chạm xe buýt với tường; dời xe buýt vào giữa đường.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Thiếu đa dạng:** 30/30 ảnh cùng một xe buýt, cùng tư thế nằm ngang, cùng một người áo kaki đi trước thân xe ở khoảng cách gần như cố định (đáy box person y ≈ 330–370). Chỉ 2 ảnh (16, 28) có thêm người khác. Không ảnh nào có xe con phía trước ego như kịch bản.
  2. **Mưa không thấy được:** chỉ thấy mặt đường ướt/phản chiếu ở khoảng một nửa số ảnh, không có hạt mưa, giọt nước trên ống kính hay người cầm ô. Khoảng 6 ảnh trong hầm/gầm cầu (08, 20, 22, 23, 24, 26) không phải đêm mưa.
  3. **Lỗi đặt vật thể và nhãn rác:** xe buýt lấn vỉa hè hoặc cắm vào tường/cột (02, 05, 08, 13, 16, 22, 23, 30). Nhãn có 457 instance `bbox = null` (308 car, 149 person) và nhiều mảnh xe dưới gầm xe buýt với visibility < 0.1 hoặc box < 20 px (05, 07, 08, 13, 21, 25, 26, 30) → phải lọc.
- Tình huống còn thiếu: Người **khuất một phần** sau xe buýt (visibility 0.2–0.7) — hiện người sau xe buýt luôn bị che 100% (149 người v=0); trẻ em; người cầm ô/áo mưa; người đi xe hai bánh; xe con dừng trước ego; xe buýt đặt chéo hoặc đang đỗ dọc lề; giao thông đông; mưa to có hạt mưa và lóa đèn pha ngược chiều.
- Đề xuất kịch bản cho lần chạy sau:
  - Mưa 42 → 80, độ ướt mặt đường 80, sương 12 → 25; bật hạt mưa và giọt nước trên ống kính.
  - Ngẫu nhiên góc xe buýt 60–120° so với làn, khoảng cách 8–15 m, kiểm tra va chạm khi spawn (không lên vỉa hè, không đè tường/cột).
  - Spawn người đi bộ ngẫu nhiên nhiều blueprint (người lớn, trẻ em, cầm ô); cho 1–2 người đi dọc xe buýt và chụp chuỗi frame khi họ bước ra từ đầu/đuôi xe.
  - Đặt 1 xe con dừng trước ego và tăng NPC thực sự xuất hiện trong khung hình.
  - Tách các vị trí trong hầm thành nhóm riêng hoặc loại khỏi S-01.
  - Khi xuất nhãn: bỏ instance `bbox = null`, lọc `visibility < 0.1` hoặc box < 20 px, thêm cờ `truncated` (ảnh 14) và cờ thiếu sáng (ảnh 24, 27).
