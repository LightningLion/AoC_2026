from pathlib import Path

import pytest

from solutions.day01.day01 import count_containers, part1, part2

EXAMPLES_PATH = Path(__file__).parent / "examples"


@pytest.mark.parametrize(
    ("input_path", "expected_result"),
    [
        (Path(EXAMPLES_PATH / "example.txt"), 186276),
    ],
)
def test_part1(input_path: Path, expected_result: int):
    lines = input_path.read_text().splitlines()
    containers = count_containers(lines)

    assert part1(containers) == expected_result


@pytest.mark.parametrize(
    ("input_path", "expected_result"),
    [
        (Path(EXAMPLES_PATH / "example.txt"), 193050),
    ],
)
def test_part2(input_path: Path, expected_result: int):
    lines = input_path.read_text().splitlines()
    containers = count_containers(lines)

    assert part2(containers) == expected_result
