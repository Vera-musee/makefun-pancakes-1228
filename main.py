"""One-Line Recipe for the Perfect Pancakes - make.fun entry."""
import os
from pathlib import Path

LINE = "Whisk 2 cups flour, 2 tsp baking powder, 1/2 tsp soda, salt, 1 1/2 cups buttermilk, 2 eggs; rest 10 min, fry in butter on medium-low, flip when bubbles pop and edges set, never press."
LIMIT = 200


def main():
    assert "\n" not in LINE, "entry must stay on one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
