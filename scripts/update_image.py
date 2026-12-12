#!/usr/bin/env python3
"""Заменяет один image-тег в infra/deployment.yaml (без внешних зависимостей)."""
import re
import sys
from pathlib import Path

def main():
    if len(sys.argv) != 3:
        print("usage: update_image.py <yaml> <new-tag>", file=sys.stderr)
        sys.exit(2)
    path = Path(sys.argv[1])
    new_tag = sys.argv[2]
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"(?m)^(\s*image:\s*ghcr\.io/[^\s:]+/alerts:)[^\s#]+")
    new_text, n = pattern.subn(r"\1" + new_tag, text)
    if n != 1:
        print(f"expected 1 match, got {n}", file=sys.stderr)
        sys.exit(1)
    path.write_text(new_text, encoding="utf-8")
    print(f"updated {path} -> {new_tag}")

if __name__ == "__main__":
    main()