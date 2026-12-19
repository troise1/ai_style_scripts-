#!/usr/bin/env python3
import argparse, json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "references" / "styles.json"

def load():
    return json.loads(DATA.read_text(encoding="utf-8"))

def main():
    parser = argparse.ArgumentParser(description="Print an AI style prompt bundle.")
    parser.add_argument("style", nargs="?", help="Style id, Chinese name, or English name fragment")
    parser.add_argument("--list", action="store_true", help="List style ids and names")
    parser.add_argument("--subject", default="[character or subject]", help="Subject text to insert")
    parser.add_argument("--scene", default="[scene]", help="Scene text to insert")
    parser.add_argument("--action", default="[action or expression]", help="Action text to insert")
    parser.add_argument("--shot", default="[shot size]", help="Shot size text to insert")
    parser.add_argument("--video", action="store_true", help="Append the motion prompt")
    args = parser.parse_args()
    data = load()
    if args.list:
        for s in data["styles"]:
            print(f"{s['id']}\t{s['name_cn']}\t{s['name_en']}")
        return
    if not args.style:
        parser.error("style is required unless --list is used")
    q = args.style.lower()
    match = None
    for s in data["styles"]:
        hay = f"{s['id']} {s['name_cn']} {s['name_en']}".lower()
        if q == s["id"].lower() or q in hay:
            match = s
            break
    if not match:
        raise SystemExit(f"No style matched: {args.style}")
    prompt = f"{args.subject}, {args.action}, {args.scene}, {args.shot}, {match['prompt']}, vertical 9:16, consistent character design, clean composition, high detail"
    if args.video:
        prompt = f"{prompt}, {data['motion_prompt']}"
    print(f"STYLE_ID: {match['id']}")
    print(f"STYLE_CN: {match['name_cn']}")
    print(f"PROMPT: {prompt}")
    print(f"NEGATIVE: {data['negative_prompt']}, {match['avoid']}")
    print(f"USE_FOR: {match['use_for']}")

if __name__ == "__main__":
    main()
