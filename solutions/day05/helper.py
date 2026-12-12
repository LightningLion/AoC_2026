"""Helper for Day05 puzzle."""

from functools import reduce
from itertools import product
from pathlib import Path

from solutions.day05.fancy_microwave import FancyMicrowave


def generate_variations(data: list) -> list:
    """"""
    variations1 = list(product(data, repeat=1))
    variations2 = list(product(data, repeat=2))
    variations3 = list(product(data, repeat=3))
    variations = variations1 + variations2 + variations3

    output = []
    for element in variations:
        output.append("".join(element))
    return output


def read_variations(filepath: Path) -> list[str]:
    """"""
    return filepath.read_text().splitlines()


def calculate_variation_values(variations: list[str]) -> tuple[list[int], list[str]]:
    my_microwave = FancyMicrowave()

    readable_instructions: list[str] = []
    reachable_numbers: list[str] = []

    for variation in variations:
        my_microwave.process_buttons(variation)
        reachable_numbers.append(f"{my_microwave.numeric_value}")
        readable_instructions.append(f"{my_microwave.numeric_value}: {variation}")

    return reachable_numbers, readable_instructions


def reduce_unique_numbers(numbers_list: list[int]) -> list[int]:
    """"""
    unique_list = list(dict.fromkeys(int(n) for n in numbers_list))
    return unique_list


def sum_numbers(numbers: list[int]) -> int:
    """"""
    from operator import add

    result = reduce(add, numbers)
    return result
