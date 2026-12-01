"""Gán nhãn tự động (person, car, bus) cho ảnh trong ai_images/ bằng YOLO, xuất ai_images/boxes.xml.

Sau đó mở lại để sửa tay:  python scripts/label_ai.py --resume ai_images/boxes.xml
"""
import argparse
from pathlib import Path
import sys

from PIL import Image
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml, write_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402

TITLE = "Day17-ai-images"          # phải trùng với scripts/label_ai.py
COCO_TO_ROAD = {"person": "person", "car": "car", "truck": "car", "bus": "bus"}  # van/xe tải -> car
MIN_SIDE = 20                      # bỏ vật nhỏ hơn ~20x20 px
WATERMARK = (0.8, 0.9)             # góc dưới phải có logo pollinations.ai (tỉ lệ theo rộng, cao ảnh)

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--weights", default="yolo11x.pt")
parser.add_argument("--conf", type=float, default=0.35)
parser.add_argument("--out", type=Path, default=ROOT / "ai_images/boxes.xml")
args = parser.parse_args()


def overlap_ratio(a, b):
    """Phần diện tích của a bị b phủ."""
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0:
        return 0.0
    return w * h / ((a[2] - a[0]) * (a[3] - a[1]))


model = YOLO(args.weights)
images, found = {}, {}
for path in sorted((ROOT / "ai_images").glob("*.png")):
    with Image.open(path) as im:
        w, h = im.size
    images[path.name] = (w, h)
    res = model.predict(str(path), conf=args.conf, verbose=False)[0]
    dets = []
    for (x1, y1, x2, y2), c in zip(res.boxes.xyxy.tolist(), res.boxes.cls.tolist()):
        label = COCO_TO_ROAD.get(model.names[int(c)])
        if not label or x2 - x1 < MIN_SIDE or y2 - y1 < MIN_SIDE:
            continue
        if x1 >= WATERMARK[0] * w and y1 >= WATERMARK[1] * h:
            continue
        if x2 - x1 > 0.8 * w:      # táp-lô / capô của chính xe ghi hình bị nhận nhầm là car
            continue
        b = [round(max(0, x1), 2), round(max(0, y1), 2), round(min(w, x2), 2), round(min(h, y2), 2)]
        dets.append((label, b))
    boxes = []
    for label, b in dets:
        # bị che: box khác có đáy thấp hơn (gần camera hơn) phủ >= 15% box này
        occ = any(o is not b and o[3] > b[3] + 2 and overlap_ratio(b, o) >= 0.15 for _, o in dets)
        trunc = b[0] <= 1 or b[1] <= 1 or b[2] >= w - 1 or b[3] >= h - 1
        boxes.append({"label": label, "bounds": b, "occluded": "1" if occ else "0",
                      "attributes": {"truncated": "true" if trunc else "false", "source": "auto"}})
    found[path.name] = boxes
    counts = {k: sum(x["label"] == k for x in boxes) for k in ROAD}
    print(path.name, counts)

write_xml(args.out, TITLE, images, found)
parse_xml(args.out, TITLE, images, ROAD)   # tự kiểm tra: label_ai.py --resume đọc được
total = sum(len(v) for v in found.values())
print(f"{len(images)} ảnh, {total} box -> {args.out}")
