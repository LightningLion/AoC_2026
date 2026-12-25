from pathlib import Path

import pytest

from solutions.day02.day02 import calculate_distance, part1, part2

EXAMPLES_PATH = Path(__file__).parent / "examples"


@pytest.mark.parametrize(
    ("input_path", "expected_result"),
    [
        (Path(EXAMPLES_PATH / "example01.txt"), 16),
        (Path(EXAMPLES_PATH / "example02.txt"), 11),
        (Path(EXAMPLES_PATH / "example03.txt"), 30),
        (Path(EXAMPLES_PATH / "example04.txt"), 35),
    ],
)
def test_part1(input_path: Path, expected_result: int):
    program = input_path.read_text().strip()
    distance_travelled = part1(program)
    assert distance_travelled == expected_result

@pytest.mark.parametrize(
    ("input_path", "expected_result"),
    [
        (Path(EXAMPLES_PATH / "example05.txt"), 32),
        (Path(EXAMPLES_PATH / "example06.txt"), 33),
        (Path(EXAMPLES_PATH / "example07.txt"), 55),
        (Path(EXAMPLES_PATH / "example08.txt"), 103),
    ],
)
def test_part2(input_path: Path, expected_result: int):
    """Test day02 part2"""
    program = input_path.read_text().strip()
    distance_travelled = part2(program)
    assert distance_travelled == expected_result
