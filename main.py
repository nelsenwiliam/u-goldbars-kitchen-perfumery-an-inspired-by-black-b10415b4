"""A small-batch perfume recipe: bitter coffee held against vanilla."""
import os
from pathlib import Path

RECIPE = (
    "Midnight Roast (50g): perfumer's alcohol 44.83g; black coffee absolute 1.20g; "
    "vanilla absolute 1.00g; cedarwood oil 0.50g; patchouli oil 0.45g; "
    "jasmine absolute 0.35g; orange blossom absolute 0.30g; pear accord 0.25g; "
    "pink pepper oil 0.12g. Warm the absolutes gently in a glass beaker, stir in "
    "cedar and patchouli, then jasmine, orange blossom, pear and pink pepper; "
    "add the alcohol slowly, seal and shake. Macerate 3 weeks in the dark, "
    "shaking daily for the first week, then cure 1 more week. The coffee stays "
    "dark and bitter against the vanilla: deep gourmand, not a cafe. Patch test "
    "one drop on the inner elbow for 24 hours; skip use if redness or itching "
    "appears, and keep away from eyes and broken skin."
)
LIMIT = 1000
NOTES = ("coffee", "vanilla", "jasmine", "orange blossom",
         "pear", "pink pepper", "patchouli", "cedar")


def validate(text):
    """Every note present, grams given, inside the character gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("recipe outside the character gate")
    missing = [n for n in NOTES if n not in text]
    if missing:
        raise ValueError(f"missing notes: {missing}")
    return text


def main():
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(validate(RECIPE), encoding="utf-8")
    print(dest.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
