"""Helper for Day05 puzzle."""

from itertools import product
from pathlib import Path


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
