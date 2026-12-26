"""Kitchen Perfumery: An Inspired-by Black Opium Recipe.

Angles drafted:
1. Lead with vanilla and let coffee sweeten into a cafe scent.
2. Coffee first, vanilla last: keep the gourmand dark rather than milky.
3. All florals up front for a bright opening, base notes after.

Winner: Angle 2. The brief wants bitter coffee against vanilla, so the mixing order itself carries the balance, and grams plus maceration and patch-test notes cover every required element.
"""

import os
from pathlib import Path

# Final recipe; coffee first and vanilla last keeps it dark, not milky.
ENTRY = "Inspired-by, not proprietary: 18g perfumer's alcohol, 2.2g vanilla absolute (10% dilution), 1.4g coffee CO2 extract, 0.9g jasmine absolute (10%), 0.7g orange blossom absolute (10%), 0.5g pear accord, 0.15g pink pepper oil, 0.8g patchouli oil, 0.6g cedarwood oil. Add coffee and pink pepper to the alcohol first, then pear and florals, patchouli and cedar next, vanilla last so the bitter coffee stays dark against it. Shake, macerate 3 weeks in the dark shaking daily, rest 1 week, chill and filter if cloudy. Patch-test diluted on the inner elbow for 24 hours; avoid broken skin, eyes and open flame."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1 to 1000 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
