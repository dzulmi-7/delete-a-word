"""Entry for make.fun bounty u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2.

Writes exactly one text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

TEXT = "Synergy. Deleted. Global productivity doubled Tuesday."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()