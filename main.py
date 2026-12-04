"""Bitcoin Price Call: One Number, One Case.

Writes one short BTC/USD forecast (at most 280 characters) for
21:00 WIB (14:00 UTC) on 5 December 2026 to /output/entry.txt.

Standard library only: the grading sandbox installs nothing.
"""

import os

FORECAST = (
    "BTC/USD $54,900 at 21:00 WIB, 5 Dec 2026. "
    "The NSA quantum panic cut BTC 14% in a day to $50,731, "
    "but the NSA itself says no immediate threat \u2014 and the low "
    "already bounced. The rebound stalls just under $55,100 "
    "resistance. If $50,731 breaks instead, the slide resumes."
)


def main() -> None:
    text = FORECAST.strip()
    # The gate scores /output/entry.txt Valid=1 only for 1-280 chars.
    if not 1 <= len(text) <= 280:
        raise ValueError(f"forecast is {len(text)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
