#!/usr/bin/env python3
# 🧪 Markdownの相対リンク切れ検査（外部URLは対象外）

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HTML_RE = re.compile(r'(?:src|href)="([^"]+)"')


def is_external(link):
    return link.startswith(("http://", "https://", "mailto:", "#", "data:", "//"))


def main():
    failures = []
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(errors="ignore")
        links = [m.group(1) for m in LINK_RE.finditer(text)]
        links += [m.group(1) for m in HTML_RE.finditer(text)]
        for raw in links:
            link = raw.strip().strip("<>").split("#")[0].split(" ")[0]
            if not link or is_external(link):
                continue
            target = md.parent / unquote(link)
            if not target.exists():
                failures.append(f"{md.relative_to(ROOT)} -> {link}")
    if failures:
        print("相対リンク切れ:")
        print("\n".join(failures))
        return 1
    print("Markdownの相対リンク切れはありません")
    return 0


if __name__ == "__main__":
    sys.exit(main())
