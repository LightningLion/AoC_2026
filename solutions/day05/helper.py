"""Helper for Day05 puzzle."""

from itertools import product
from pathlib import Path

from solutions.day05.fancy_microwave import FancyMicrowave


def generate_instruction_sequences(data: list[str]) -> list[str]:
    """Generate variations of one to three elements, allowing repetitions."""
    return [
        "".join(variation)
        for size in range(1, 4)
        for variation in product(data, repeat=size)
    ]


def read_instruction_sequences(filepath: Path) -> list[str]:
    """"""
    return filepath.read_text(encoding="UTF-8").splitlines()


def evaluate_instruction_sequences(instruction_sequences: list[str]) -> list[int]:
    microwave = FancyMicrowave()

    reachable_values: list[str] = []

    for variation in instruction_sequences:
        microwave.execute_sequence(variation)
        reachable_values.append(microwave.display_value)

    return reachable_values


def get_unique_reachable_values(values: list[int]) -> set[int]:
    """"""
    return set(values)


def sum_reachable_values(values: set[int]) -> int:
    """"""
    return sum(values)


def get_next_reachable_values(initial_value: int, operations: list[str]) -> set[int]:
    """"""
    reachable_values: set[int] = set()

    for operation in operations:
        microwave = FancyMicrowave(initial_value)
        microwave.press_button(operation)
        if microwave.display_value <= 9999:
            reachable_values.add(microwave.display_value)

    return reachable_values
