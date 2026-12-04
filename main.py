"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (20 words, <=140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, deterministic, no network, no input.
"""

import os

ENTRY = (
    "Next week, Saturn enters your wallet: the coin you sold moons, "
    "the one you kept flatlines, and rent is due."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
