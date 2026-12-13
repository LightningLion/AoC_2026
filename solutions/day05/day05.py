"""AoC - Day 5"""

from collections import deque
from pathlib import Path

from solutions.day05.helper import (
    get_next_reachable_values,
    evaluate_instruction_sequences,
    generate_instruction_sequences,
    get_unique_reachable_values,
    sum_reachable_values,
)


PUZZLE_PATH = Path("./inputs/day05.txt")


def part1(available_buttons: list[str]) -> int:
    """Calculate the sum of all reachbable values with up to 3 buttons."""
    instruction_sequences = generate_instruction_sequences(available_buttons)
    reachable_values = evaluate_instruction_sequences(instruction_sequences)

    unique_reachable_values = get_unique_reachable_values(reachable_values)
    result = sum_reachable_values(unique_reachable_values)

    return result


def part2(available_buttons: list[str]) -> int:
    """Calculate the sum of all reachable 4-digit values."""

    reachable_values: set[int] = {0}
    values_to_process = deque([0])
    # values_to_process.put(0)  # FancyMicrowave display starts from 0

    while values_to_process:
        current_value = values_to_process.popleft()
        next_values = get_next_reachable_values(current_value, available_buttons)

        for value in next_values:
            if value not in reachable_values:
                reachable_values.add(value)
                values_to_process.append(value)

    result = sum_reachable_values(reachable_values)

    return result


def main() -> None:
    """Run puzzle."""
    available_buttons: list[str] = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()
    # Part 01
    # Calculate the sum of all the unique reachable values
    print(f"[Day05/Part1] The sum of the reachable values is: {part1(available_buttons)}")

    # Part 02
    # Calculate the sum of all reachable 4-digit values with limitless instructions
    print(f"[Day05/Part2] The sum of the reachable values is: {part2(available_buttons)}")


if __name__ == "__main__":
    main()
