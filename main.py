import os
from pathlib import Path

LINE = (
    "Sorry I'm late — "
    "'He rides free,' the 6:40 driver said, "
    "after a goat in a school backpack ate my ticket, "
    "took my window seat, "
    "and left me paying twice to stand."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
