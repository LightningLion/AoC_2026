from pathlib import Path

from solutions.day02.day02 import calculate_distance

EXAMPLE01_PATH = Path(__file__).parent / "example01.txt"
EXAMPLE02_PATH = Path(__file__).parent / "example01.txt"
EXAMPLE03_PATH = Path(__file__).parent / "example01.txt"
EXAMPLE04_PATH = Path(__file__).parent / "example01.txt"


def test_part1_example01():
    program = EXAMPLE01_PATH.read_text().strip()
    distance_travelled = calculate_distance(program)
    assert distance_travelled, 16


def test_part1_example02():
    program = EXAMPLE02_PATH.read_text().strip()
    distance_travelled = calculate_distance(program)
    assert distance_travelled, 11


def test_part1_example03():
    program = EXAMPLE03_PATH.read_text().strip()
    distance_travelled = calculate_distance(program)
    assert distance_travelled, 30


def test_part1_example04():
    program = EXAMPLE04_PATH.read_text().strip()
    distance_travelled = calculate_distance(program)
    assert distance_travelled, 35
