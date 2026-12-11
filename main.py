"""3-Ingredient Home Recipe entry for BadJimBoss/three-ingredient-recipe.

Write the one-line recipe to /output/entry.txt. The line is 148
characters, within the 160-character limit: three ingredients,
one trick, a result people can almost taste.
Revised after a local run confirmed entry.txt matches the line exactly.
Second revision in the repository session, same line, for the transcript gate.
"""

import os
from pathlib import Path

LINE = (
    "Eggs, brown butter, and parmesan: soft-scramble low and slow, "
    "spoon the nutty butter over, shower with cheese — tastes like "
    "a Paris hotel breakfast."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
