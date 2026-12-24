from pathlib import Path

import pytest

from solutions.day07.day07 import part1
from solutions.day07.coordinates_map import Coordinate

INPUTS_PATH = Path("./inputs")
EXAMPLES_PATH = Path(__file__).parent / "examples"


@pytest.mark.parametrize(
    ("input_path", "expected_north", "expected_west"),
    [
        (Path(EXAMPLES_PATH / "example01.txt"), 10185, 13797),
    ],
)
def test_part1(input_path: Path, expected_north: int, expected_west: int) -> None:
    """Test part1 with the example"""
    instructions: list[str] = input_path.read_text(encoding="UTF-8").splitlines()
    result: Coordinate = part1(instructions)

    assert expected_north == result.north_value
    assert expected_west == result.west_value
