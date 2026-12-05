"""Write one short ETH forecast for tomorrow.

Reads no input, uses no network. Writes the forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

FORECAST = """Call: ETH trades up to $1,420 tomorrow, from ~$1,300 now.

Thesis: today was a liquidation cascade, not spot distribution. A record $3.76B of positions was liquidated on Dec 4, ETH printed $1,243 — its lowest since Jan 2023 — while BTC fell 16% alongside it. The forced sellers are now exhausted, and $1,300 is holding as the level the market defended all day. Dip buyers step in and trapped shorts cover, pushing ETH back to $1,414, today's open.

Wrong if: ETH closes the day below $1,243. A fresh low would mean real spot selling, not a flush, and the bounce thesis dies.
"""


def main() -> None:
    text = FORECAST.strip() + "\n"
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"forecast is {len(text)} chars, must be 1-600")
    if not text.strip():
        raise SystemExit("forecast is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
