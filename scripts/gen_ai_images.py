"""Sinh ảnh dashcam theo 5 nhóm của SCENARIO.md qua Pollinations.ai (không cần GPU).

python scripts/gen_ai_images.py --out ai_images_v2 --per-group 8
Chạy lại được: ảnh đã có sẽ bỏ qua. Mỗi ảnh ghi prompt + seed vào gen_log.json.
"""
import argparse
import io
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

CAMERA = ("Dashcam photo at driver eye level looking down the lane, no dashboard visible, "
          "realistic photo, natural colors, correct anatomy")

# Mỗi nhóm có 2 biến thể prompt để ảnh đa dạng hơn; ảnh lẻ dùng biến thể 1, ảnh chẵn dùng biến thể 2.
PROMPTS = {
    "g1": [  # Trẻ em xuất hiện từ sau xe buýt đang đỗ
        "Residential street in Hanoi, Vietnam, daytime. A large white and green city bus is parked at the "
        "right curb about 10 meters ahead. A Vietnamese schoolchild in a white shirt and dark blue shorts with "
        "a backpack is stepping out from behind the front of the parked bus into the road. Tube houses, "
        "motorbikes parked on the sidewalk, overhead electric wires.",
        "Narrow neighborhood street in Ho Chi Minh City, Vietnam, afternoon. A yellow city bus is stopped at a "
        "bus stop on the right side of the road. A small Vietnamese child is running out into the road from "
        "behind the back of the bus, partly hidden by the bus. Shop houses, a few motorbikes, trees.",
    ],
    "g2": [  # Đêm mưa, người băng qua đường
        "Hanoi street at night in heavy rain. A pedestrian in a colorful plastic raincoat is crossing the road "
        "on a zebra crossing in front of the car, lit by the headlights. Wet asphalt with long reflections of "
        "street lights and shop signs, visible rain streaks, motorbike riders in raincoats.",
        "Wide city road in Vietnam at night, pouring rain. Two people holding umbrellas are crossing the road "
        "between cars, a city bus with lights on in the next lane. Puddles, water droplets and rain streaks, "
        "glare from oncoming headlights, dark low-light grainy photo.",
    ],
    "g3": [  # Ngõ hẹp ban ngày, nhiều người và xe đỗ
        "Narrow alley in the Hanoi old quarter, daytime. Small cars parked along both sides, several people "
        "walking in the alley, a street vendor with a carrying pole, motorbikes, tube houses with balconies "
        "and potted plants, tangled electric wires overhead.",
        "Small residential alley in Saigon, bright daytime. A parked white car and a parked taxi on the left, "
        "a mother walking with a child and an old man on the right, motorbikes parked in front of houses, "
        "laundry on balconies.",
    ],
    "g4": [  # Sương mù hoặc ngược sáng
        "Suburban road in northern Vietnam in dense morning fog, very low visibility. A city bus and two cars "
        "ahead with taillights glowing through the fog, a person standing on the roadside shoulder, rice "
        "fields and trees fading into grey haze.",
        "Vietnamese city road at sunset with strong backlight, the low sun directly ahead causing lens glare. "
        "A bus and several cars ahead appear as dark silhouettes, a pedestrian standing at the roadside, "
        "motorbikes, long shadows toward the camera.",
    ],
    "g5": [  # Giờ tan tầm đông đúc
        "Evening rush hour on a crowded street in Ho Chi Minh City. Dense traffic of motorbikes, a city bus in "
        "the next lane, several cars ahead, pedestrians waiting and crossing at the corner, shop signs and "
        "street lights turning on.",
        "Busy intersection in Hanoi at rush hour, late afternoon. A city bus turning ahead, taxis and cars, "
        "hundreds of motorbikes, people crossing the road on a zebra crossing, traffic lights, trees and "
        "shop houses.",
    ],
}


def fetch(prompt, seed, width, height):
    query = urllib.parse.urlencode(dict(width=width, height=height, seed=seed, model="flux",
                                        nologo="true", enhance="false"))
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) + "?" + query
    req = urllib.request.Request(url, headers={"User-Agent": "day17-lab-client"})
    return urllib.request.urlopen(req, timeout=300).read()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=Path("ai_images_v2"))
    ap.add_argument("--per-group", type=int, default=8)
    ap.add_argument("--width", type=int, default=960)
    ap.add_argument("--height", type=int, default=540)
    ap.add_argument("--retries", type=int, default=12)
    ap.add_argument("--pause", type=float, default=20, help="nghỉ giữa hai ảnh (giây)")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    log_path = args.out / "gen_log.json"
    log = json.loads(log_path.read_text()) if log_path.exists() else []
    done = {row["file"] for row in log}

    for group, variants in PROMPTS.items():
        for i in range(1, args.per_group + 1):
            name = f"{group}_{i:02d}.png"
            if name in done and (args.out / name).exists():
                continue
            prompt = f"{variants[(i - 1) % len(variants)]} {CAMERA}"
            seed = 3000 + 100 * int(group[1]) + i
            for attempt in range(args.retries):
                try:
                    t0 = time.time()
                    data = fetch(prompt, seed, args.width, args.height)
                    image = Image.open(io.BytesIO(data)).convert("RGB")
                    image.save(args.out / name)
                    log.append(dict(file=name, group=group, variant=(i - 1) % len(variants) + 1, prompt=prompt,
                                    seed=seed, size=list(image.size), tool="Pollinations.ai", model="flux"))
                    log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False))
                    print(f"{name} {image.size} {time.time() - t0:.0f}s", flush=True)
                    break
                except Exception as error:  # 402/429 khi bị giới hạn tốc độ: chờ rồi thử lại
                    wait = min(60 * (attempt + 1), 300)
                    print(f"{name} lần {attempt + 1} lỗi: {error}; chờ {wait}s", flush=True)
                    time.sleep(wait)
            time.sleep(args.pause)
    print(f"Xong: {len(log)} ảnh trong {args.out}")


if __name__ == "__main__":
    main()
