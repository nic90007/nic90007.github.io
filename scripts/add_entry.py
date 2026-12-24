#!/usr/bin/env python3
"""
Add or update a book or game entry in catalog.json for 读书与游戏小站 (nic90007.github.io).

Examples:
  python3 scripts/add_entry.py game \
    --id my-new-game \
    --title "新游戏名称" \
    --description "一句话简介" \
    --intro "详细玩法介绍" \
    --controls "操作说明" \
    --tags "标签1,标签2,标签3" \
    --play-url "https://nic90007.github.io/my-new-game/" \
    --repo-url "https://github.com/nic90007/my-new-game" \
    --cta "开始游玩"

  python3 scripts/add_entry.py book \
    --id my-new-book \
    --title "新书书名" \
    --author "作者 · 出版社 2026" \
    --summary "一句话看点" \
    --pages 42 \
    --url "https://nic90007.github.io/my-new-book/"
"""
import argparse
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog.json"


def load_catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def save_catalog(data):
    CATALOG_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def upsert(items, entry, prepend=True):
    for i, existing in enumerate(items):
        if existing.get("id") == entry["id"]:
            items[i] = {**existing, **entry}
            return "updated"
    if prepend:
        items.insert(0, entry)
    else:
        items.append(entry)
    return "added"


def main():
    parser = argparse.ArgumentParser(description="Update catalog.json on 读书与游戏小站")
    sub = parser.add_subparsers(dest="kind", required=True)

    g = sub.add_parser("game", help="Add or update a game entry")
    g.add_argument("--id", required=True)
    g.add_argument("--title", required=True)
    g.add_argument("--description", required=True)
    g.add_argument("--intro", default="")
    g.add_argument("--controls", default="手机触控与电脑键盘均可操作")
    g.add_argument("--tags", default="H5小游戏")
    g.add_argument("--badge", default="新作")
    g.add_argument("--theme", default="ocean", choices=["ocean", "sky", "indigo", "maroon", "forest"])
    g.add_argument("--accent-btn", default="gold", choices=["gold", "cyan", "coral"])
    g.add_argument("--cta", default="立即游玩")
    g.add_argument("--play-url", required=True)
    g.add_argument("--repo-url", default="")
    g.add_argument("--cover-image", default="")
    g.add_argument("--icon-type", default="sail", choices=["sail", "jet", "tetris", "castle", "blocks"])
    g.add_argument("--featured", action="store_true")

    b = sub.add_parser("book", help="Add or update a book/reading entry")
    b.add_argument("--id", required=True)
    b.add_argument("--title", required=True)
    b.add_argument("--english-title", default="")
    b.add_argument("--author", required=True)
    b.add_argument("--summary", required=True)
    b.add_argument("--cover-sub", default="")
    b.add_argument("--cover-badge", default="读书图解")
    b.add_argument("--cover-theme", default="navy", choices=["navy", "forest", "amber", "yellow"])
    b.add_argument("--pages", type=int, default=0)
    b.add_argument("--short-label", default="看精华版")
    b.add_argument("--full-label", default="阅读完整版")
    b.add_argument("--slides-label", default="")
    b.add_argument("--url", required=True)
    b.add_argument("--repo-url", default="")

    v = sub.add_parser("video", help="Add or update a 3D cutaway explainer video entry")
    v.add_argument("--id", required=True)
    v.add_argument("--title", required=True)
    v.add_argument("--short-title", default="")
    v.add_argument("--category", default="科学原理")
    v.add_argument("--badge", default="最新 · 3D 剖面科普")
    v.add_argument("--duration", default="01:05")
    v.add_argument("--summary", required=True)
    v.add_argument("--highlights", default="")
    v.add_argument("--tags", default="60秒3D剖面")
    v.add_argument("--poster", required=True)
    v.add_argument("--video-url", required=True)

    args = parser.parse_args()
    data = load_catalog()
    today = datetime.date.today().isoformat()

    if args.kind == "game":
        entry = {
            "id": args.id,
            "title": args.title,
            "badge": args.badge,
            "publishedAt": today,
            "theme": args.theme,
            "accentBtn": args.accent_btn,
            "description": args.description,
            "intro": args.intro or args.description,
            "controls": args.controls,
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
            "ctaText": args.cta,
            "playUrl": args.play_url,
            "repoUrl": args.repo_url,
            "iconType": args.icon_type,
            "featured": args.featured,
        }
        if args.cover_image:
            entry["coverImage"] = args.cover_image
        action = upsert(data["games"], entry, prepend=True)
        print(f"[game] {action}: {args.title} ({args.play_url})")
    elif args.kind == "video":
        data.setdefault("videos", [])
        entry = {
            "id": args.id,
            "title": args.title,
            "shortTitle": args.short_title or args.title,
            "category": args.category,
            "badge": args.badge,
            "duration": args.duration,
            "resolution": "1080×1920 竖屏",
            "publishedAt": today,
            "summary": args.summary,
            "highlights": [h.strip() for h in args.highlights.split(",") if h.strip()],
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
            "poster": args.poster,
            "videoUrl": args.video_url,
        }
        action = upsert(data["videos"], entry, prepend=True)
        print(f"[video] {action}: {args.title} ({args.video_url})")
    else:
        entry = {
            "id": args.id,
            "title": args.title,
            "englishTitle": args.english_title,
            "author": args.author,
            "coverBadge": args.cover_badge,
            "coverHeadline": args.title,
            "coverSub": args.cover_sub or args.summary,
            "coverTheme": args.cover_theme,
            "summary": args.summary,
            "pages": args.pages,
            "hasVideo": True,
            "shortLabel": args.short_label,
            "fullLabel": args.full_label,
            "slidesLabel": args.slides_label or (f"翻图解 · {args.pages}页" if args.pages else "翻图解"),
            "url": args.url,
            "repoUrl": args.repo_url,
            "publishedAt": today,
        }
        action = upsert(data["books"], entry, prepend=True)
        print(f"[book] {action}: {args.title} ({args.url})")

    save_catalog(data)
    print(
        f"Updated {CATALOG_PATH} -> videos={len(data.get('videos', []))}, "
        f"books={len(data['books'])}, games={len(data['games'])}"
    )


if __name__ == "__main__":
    main()
