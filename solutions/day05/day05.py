"""AoC - Day 5"""

from pathlib import Path

from solutions.day05.helper import generate_variations


PUZZLE_PATH = Path("./inputs/day05.txt")


def main() -> None:
    """Run puzzle."""
    data: list[str] = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()
    variations = generate_variations(data)


if __name__ == "__main__":
    main()
