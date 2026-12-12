"""AoC - Day 5"""

from pathlib import Path

from solutions.day05.helper import calculate_variation_values, generate_variations, reduce_unique_numbers, sum_numbers


PUZZLE_PATH = Path("./inputs/day05.txt")


def part1(data: list[str]) -> int:
    variations = generate_variations(data)
    reachable_numbers, _ = calculate_variation_values(variations)

    unique_numbers = reduce_unique_numbers(reachable_numbers)
    result = sum_numbers(unique_numbers)

    return result


def main() -> None:
    """Run puzzle."""
    data: list[str] = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()
    # Part 01
    # Calculate the of all the unique reachable numbers
    print(f"[Day05/Part1] The sum of the reachable numbers is: {part1(data)}")


if __name__ == "__main__":
    main()
