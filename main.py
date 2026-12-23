#!/usr/bin/env python3
"""One word for Wi-Fi speed right now, plus a punchy note of eight words or fewer."""
import os
from pathlib import Path

ENTRY = "Teleporting. Clicked tomorrow; it loaded yesterday."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
