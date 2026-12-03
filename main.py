"""Bitcoin Prediction Price Tomorrow — writes the forecast to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
only white space. The forecast below is 277 characters.
"""

FORECAST = (
    "Bitcoin closes 6 December at $56,200. "
    "The 3 December washout to $50,855 \u2014 a 13% plunge on record ETF "
    "outflows and cryptography fears \u2014 was capitulation: buyers already "
    "reclaimed $53,600. "
    "A 61.8% retracement of the $8,700 drop lands at $56,200. "
    "Wrong if it closes below $50,855."
)


def main() -> None:
    import os

    text = FORECAST
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars, must be 1-280"
    assert text.strip(), "forecast must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
