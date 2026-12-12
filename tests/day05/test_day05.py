from pathlib import Path

import pytest

from helpers.files import write_lines
from solutions.day05.day05 import part1
from solutions.day05.fancy_microwave import FancyMicrowave
from solutions.day05.helper import generate_variations, reduce_unique_numbers, sum_numbers

INPUTS_PATH = Path("./inputs")
PROCESSED_PATH = Path("./inputs/processed/day05")
EXAMPLES_PATH = Path(__file__).parent / "examples"


@pytest.mark.parametrize(
    ("input_path", "output_path", "expected"),
    [
        ((EXAMPLES_PATH / "example01.txt"), (EXAMPLES_PATH / "processed" / "example01_variations.txt"), 258),
        ((INPUTS_PATH / "day05.txt"), (PROCESSED_PATH / "input_variations.txt"), 819),
    ],
)
def test_generate_variations(input_path: Path, output_path: Path, expected: int) -> None:
    """
    Verify generate_variations method creates the expected number of results.
    There are N possible buttons took in groups of up to K, with repetitions and with order mattering.
    Therefore the formula is Variations with Repetitions of n elements taken k by k.
    Since the puzzle specifies up to 3 button presses, the total number of variations is:
    VR(n, 1) + VR(n, 2) + VR(n, 3)
    For example01 (6 buttons) that's: 6 + 6^2 + 6^3 = 256
    For input (9 buttons) that's: 9 + 9^2 + 9^3 = 9 + 81 + 729
    """
    data: list[str] = input_path.read_text(encoding="UTF-8").splitlines()
    variations = generate_variations(data)

    assert len(variations) == expected


@pytest.mark.parametrize(
    ("instruction", "expected"),
    [
        ("[1]", 1),
        ("[1][2][3]", 123),
        ("[9][*9]", 81),
        ("[9][9][/2]", 49),
        ("[9][*9][oct]", 121),
        ("[9][3][9->7]", 73),
        ("[9][9][bksp]", 9),
        ("[9][bksp]", 0),
        ("[bksp][bksp][bksp]", 0),
    ],
)
def test_fancymicrowave_process_buttons(instruction: str, expected: int) -> None:
    """Test all possible types of instructions, with different number values."""
    my_microwave = FancyMicrowave()
    my_microwave.process_buttons(instruction)
    assert my_microwave.numeric_value == expected


@pytest.mark.parametrize(
    ("input_path", "output_prefix"),
    [
        ((EXAMPLES_PATH / "processed" / "subset01_variations.txt"), "subset01"),
        ((EXAMPLES_PATH / "processed" / "example01_variations.txt"), "example01"),
        ((PROCESSED_PATH / "input_variations.txt"), "input"),
    ],
)
def test_generate_results(input_path: Path, output_prefix: str) -> None:
    """"""
    my_microwave = FancyMicrowave()

    data: list[str] = input_path.read_text().splitlines()

    list_lines: list[str] = []
    reachable_numbers: list[str] = []

    for instruction in data:
        my_microwave.process_buttons(instruction)
        list_lines.append(f"{my_microwave.numeric_value}: {instruction}")
        reachable_numbers.append(f"{my_microwave.numeric_value}")

    write_lines(list_lines, Path(EXAMPLES_PATH / "processed" / f"{output_prefix}_readable_format.txt"))
    write_lines(reachable_numbers, Path(EXAMPLES_PATH / "processed" / f"{output_prefix}_reachable_numbers.txt"))


@pytest.mark.parametrize(
    ("input_path", "expected"),
    [
        (Path(EXAMPLES_PATH / "processed" / "subset01_reachable_numbers.txt"), 4268),
        (Path(EXAMPLES_PATH / "processed" / "example01_reachable_numbers.txt"), 4268),
        (Path(EXAMPLES_PATH / "processed" / "input_reachable_numbers.txt"), 17676),
    ],
)
def test_reachable_numbers(input_path: Path, expected: int) -> None:
    """"""
    reachable_numbers = input_path.read_text().splitlines()
    unique_numbers = reduce_unique_numbers(reachable_numbers)
    result = sum_numbers(unique_numbers)

    assert result == expected


@pytest.mark.parametrize(
    ("input_path", "expected"),
    [
        (Path(EXAMPLES_PATH / "example01.txt"), 4268),
        (Path(INPUTS_PATH / "day05.txt"), 17676),
    ],
)
def test_part1(input_path: Path, expected: int) -> None:
    """"""
    data: list[str] = input_path.read_text(encoding="UTF-8").splitlines()
    assert part1(data) == expected
