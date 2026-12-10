"""AoC - Day 5"""

from pathlib import Path


PUZZLE_PATH = Path("./inputs/day05.txt")


def main() -> None:
    """Run puzzle."""
    data: list[str] = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()


if __name__ == "__main__":
    main()
