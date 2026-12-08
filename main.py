#!/usr/bin/env python3
"""Entry for make.fun's "Prediction: Solana's Lowest Price in the Next 24 Hours".

Writes the entry line to /output/entry.txt; MAKEFUN_OUTPUT_DIR overrides the
output directory.
"""

import os
from pathlib import Path

ENTRY_LINE = "SOL lowest $57.85 — the triple-tested $58.58 floor gives way in a liquidity sweep as post-crash consolidation ends; buyers defend $57."


def main():
    if not 1 <= len(ENTRY_LINE) <= 180 or "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("ENTRY_LINE must be a single line of 1-180 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
