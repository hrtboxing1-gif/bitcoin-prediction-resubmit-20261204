"""Bitcoin Prediction Price Tomorrow — resubmission entry.

Writes the forecast in entry.txt to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt locally). The forecast text is 275 UTF-8
characters, inside the competition gate of 1-280 characters, and calls a
$54,000 close on Dec 6.
"""

import os

# Forecast resubmitted 2026-12-04: $54,000 close on Dec 6 (bear market -40% YTD,
# four of last five Decembers red, oversold after Dec 3 crash to $50,855,
# $90M of shorts at $54,000-$54,500).

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    assert text, "entry.txt must not be empty"
    assert len(text.encode("utf-8")) <= 280, "entry exceeds the 280-character gate"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
