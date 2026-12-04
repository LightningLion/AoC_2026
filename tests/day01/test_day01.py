from pathlib import Path

from solutions.day01.day01 import count_containers, part1, part2

EXAMPLE_PATH = Path(__file__).parent / "example.txt"


def test_part1_example():
    lines = EXAMPLE_PATH.read_text().splitlines()
    containers = count_containers(lines)

    assert part1(containers) == 186276


def test_part2_example():
    lines = EXAMPLE_PATH.read_text().splitlines()
    containers = count_containers(lines)

    assert part2(containers) == 193050
