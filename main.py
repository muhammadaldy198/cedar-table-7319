"""Smoking-wood Santal 33-inspired recipe, dry sandalwood first.

Sandalwood and cedar carry more than half the oils, iris and leather
read clearly, and cardamom stays a spark. Pure standard library.
"""

import os

LINES = [
    "Smoking Wood: Santal 33-inspired 100g beginner batch",
    "Use cosmetic-grade oils/accords only, within supplier/IFRA limits.",
    "Weigh on a 0.1g scale into a glass bottle, taring before each oil.",
    "BASE (scale 11.5g): Australian sandalwood oil 5.6g, cedarwood oil 3.1g,",
    "leather accord 2.0g, papyrus accord 0.8g. Swirl 30 seconds.",
    "HEART (15.7g): iris accord 1.7g, ambrox accord 1.6g, violet accord 0.9g. Swirl.",
    "TOP (17.2g): cardamom oil 1.5g. Swirl. Add perfumer's alcohol 82.8g.",
    "Cap and shake 1 minute. Checkpoint: scale reads 100.0g; oils are 17.2%.",
    "Macerate sealed, cool and dark, for 4 weeks. Shake 10 seconds daily in",
    "week 1, then twice weekly. Smell a strip on day 14 and day 28: dry",
    "sandalwood and suede leather lead, iris powder second, cardamom a spark.",
    "If cloudy, rest 48 hours, then pour through a coffee filter.",
    "WARNING patch test: put one drop on your inner elbow and wait 24 hours",
    "before wider use. Stop if red or itchy. Keep from eyes, flame, children.",
    "Never put undiluted oils on skin.",
]
TEXT = "\n".join(LINES)


def main():
    amounts = [5.6, 3.1, 2.0, 0.8, 1.7, 1.6, 0.9, 1.5, 82.8]
    assert round(sum(amounts), 1) == 100.0
    assert round(sum(amounts[:8]), 1) == 17.2
    assert amounts[0] == max(amounts[:8])
    assert amounts[0] + amounts[1] > sum(amounts[:8]) / 2
    for note in ("sandalwood", "cardamom", "iris", "violet",
                 "ambrox", "leather", "papyrus", "cedar"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "100.0g" in TEXT and "patch test" in TEXT and "4 weeks" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
