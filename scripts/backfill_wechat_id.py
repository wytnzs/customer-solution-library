#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""回填客户档案的 wechat_id：从 aliases/正文里的「微信：wxid」提取。

用法：
    python scripts/backfill_wechat_id.py --base "<客户库>"
    python scripts/backfill_wechat_id.py --base "<客户库>" --apply
    python scripts/backfill_wechat_id.py --base "<客户库>" --json
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import customer_library as cl  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    base = Path(a.base).expanduser().resolve()
    profile_dir = base / "01-客户档案"
    if not profile_dir.is_dir():
        raise SystemExit(f"找不到客户档案目录：{profile_dir}")

    filled, skipped, missing = [], [], []
    for path in sorted(profile_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        fm = cl.extract_frontmatter(text)
        existing = str(fm.get("wechat_id", "") or "").strip()
        if existing:
            skipped.append({"file": path.name, "wechat_id": existing})
            continue
        wechat = cl.extract_wechat_id(text)
        if not wechat:
            missing.append(path.name)
            continue
        filled.append({"file": path.name, "wechat_id": wechat})
        if a.apply:
            path.write_text(cl._set_frontmatter_fields(text, {"wechat_id": wechat}), encoding="utf-8")

    payload = {"base": str(base), "applied": bool(a.apply),
               "filled": filled, "skipped": skipped, "missing": missing,
               "summary": {"filled": len(filled), "skipped": len(skipped), "missing": len(missing)}}
    if a.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("# 回填 wechat_id" + ("（已落盘）" if a.apply else "（预览，未落盘）"))
        print(f"- 已有：{len(skipped)}；将补：{len(filled)}；没找到微信号：{len(missing)}")
        for item in filled[:20]:
            print(f"  - {item['file']} -> {item['wechat_id']}")
        if missing:
            print(f"- 没微信号的档案：{'、'.join(missing[:20])}")
        if not a.apply:
            print("执行需加 --apply。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
