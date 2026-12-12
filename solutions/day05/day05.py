"""AoC - Day 5"""

from pathlib import Path

from solutions.day05.helper import evaluate_instruction_sequences, generate_instruction_sequences, get_unique_reachable_values, sum_reachable_values


PUZZLE_PATH = Path("./inputs/day05.txt")


def part1(data: list[str]) -> int:
    instruction_sequences = generate_instruction_sequences(data)
    reachable_values = evaluate_instruction_sequences(instruction_sequences)

    unique_reachable_values = get_unique_reachable_values(reachable_values)
    result = sum_reachable_values(unique_reachable_values)

    return result


def main() -> None:
    """Run puzzle."""
    data: list[str] = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()
    # Part 01
    # Calculate the of all the unique reachable numbers
    print(f"[Day05/Part1] The sum of the reachable numbers is: {part1(data)}")


if __name__ == "__main__":
    main()
