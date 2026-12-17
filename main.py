"""Write one cold brew concentrate recipe to /output/entry.txt.

The recipe is built around a 1:8 coffee-to-water concentrate
(100 g coffee to 800 g water) that is diluted 1:1 before drinking,
which lands the finished cup near a balanced 1:16 strength.
"""

import os

RECIPE = (
    "Mix 100g sea-salt-coarse coffee + 800g cold filtered water (1:8) "
    "in jar; stir, lid on, fridge 18h. Strain via paper. "
    "Secret: never squeeze grounds. Dilute 1:1 with water over ice."
)

MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(RECIPE)} chars, cap is {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
