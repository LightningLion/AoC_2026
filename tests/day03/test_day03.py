from pathlib import Path

import pytest

from solutions.day03.day03 import part1

EXAMPLES_PATH = Path(__file__).parent / "examples"


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        ("example01.txt", 1),
        ("example02.txt", 1),
        ("example03.txt", 1),
        ("example04.txt", 1),
        ("example05.txt", 2),
        ("example06.txt", 2),
        ("example07.txt", 2),
        ("example08.txt", 2),
        ("example09.txt", 5),
        ("example10.txt", 30),
    ],
)
def test_part1_examples(filename: str, expected: int) -> None:
    data = (EXAMPLES_PATH / filename).read_text().splitlines()

    assert part1(data) == expected
