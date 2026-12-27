"""Write the final Black Opium-inspired DIY perfumery entry.

The recipe is a small 25.00 g batch at 20% concentrate strength.
Bitter coffee is deliberately weighed above vanilla so the result
reads as a deep gourmand rather than a sweet cafe or dessert scent.
Only the Python standard library is used.
"""

import os
from pathlib import Path


ENTRY = """BLACK OPIUM-INSPIRED DIY EDP - 25.00g at 20% (5.00g concentrate)
Bitter coffee beats vanilla 1.90g to 1.45g (3.35g = 67% of concentrate): deep gourmand, not sweet cafe/dessert.
Weigh on 0.01g scale: coffee absolute 1.90g; vanilla absolute 1.45g; patchouli essential oil 0.45g; cedarwood essential oil 0.40g; jasmine absolute 0.30g; orange blossom absolute 0.25g; pear ester (ethyl decadienoate) 0.15g; pink pepper essential oil 0.10g; perfumer's alcohol 20.00g. Total 25.00g.
Method: 1) Stir patchouli+cedarwood into coffee+vanilla in glass (dark base first). 2) Add jasmine, orange blossom, pear; pink pepper last for lift. 3) Add alcohol slowly, swirl clear, bottle. 4) Macerate sealed, dark/cool 14 days (shake daily week 1); filter if cloudy, cure 7 more days.
Safety: patch-test inner elbow 24h; stop if red/itchy. Avoid eyes and broken/irritated skin; flammable, keep from flame. Floral+pear only 0.70g, woods 0.85g (below vanilla), so bitterness stays front.
"""


def output_path():
    """Return the entry path required by the make.fun output contract.

    The judge supplies MAKEFUN_OUTPUT_DIR; local runs without it fall
    back to /output/entry.txt. Either way the file is named entry.txt,
    which is the exact name the judge reads.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def check_entry(text):
    """Fail loudly instead of writing an entry the judge would reject."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} characters, over the 1000 limit")
    text.encode("utf-8")  # raises if the text is not valid UTF-8 encodable


def main():
    check_entry(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
