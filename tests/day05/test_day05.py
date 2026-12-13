from pathlib import Path

import pytest

from solutions.day05.day05 import part1, part2
from solutions.day05.fancy_microwave import FancyMicrowave
from solutions.day05.helper import generate_instruction_sequences

INPUTS_PATH = Path("./inputs")
PROCESSED_PATH = Path("./inputs/processed/day05")
EXAMPLES_PATH = Path(__file__).parent / "examples"


@pytest.mark.parametrize(
    ("input_path", "expected"),
    [
        ((EXAMPLES_PATH / "example01.txt"), 258),
        ((INPUTS_PATH / "day05.txt"), 819),
    ],
)
def test_generate_variations(input_path: Path, expected: int) -> None:
    """
    Verify generate_variations method creates the expected number of results.
    There are N possible buttons took in groups of up to K, with repetitions and with order mattering.
    Therefore the formula is Variations with Repetitions of n elements taken k by k.
    Since the puzzle specifies up to 3 button presses, the total number of variations is:
    VR(n, 1) + VR(n, 2) + VR(n, 3)
    For example01 (6 buttons) that's: 6 + 6^2 + 6^3 = 256
    For input (9 buttons) that's: 9 + 9^2 + 9^3 = 9 + 81 + 729
    """
    available_buttons: list[str] = input_path.read_text(encoding="UTF-8").splitlines()
    instruction_sequences = generate_instruction_sequences(available_buttons)

    assert len(instruction_sequences) == expected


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
    microwave = FancyMicrowave()
    microwave.execute_sequence(instruction)
    assert microwave.display_value == expected


@pytest.mark.parametrize(
    ("input_path", "expected"),
    [
        (Path(EXAMPLES_PATH / "example01.txt"), 4268),
        (Path(INPUTS_PATH / "day05.txt"), 17676),
    ],
)
def test_part1(input_path: Path, expected: int) -> None:
    """"""
    available_buttons: list[str] = input_path.read_text(encoding="UTF-8").splitlines()
    assert part1(available_buttons) == expected


@pytest.mark.parametrize(
    ("input_path", "expected"),
    [
        (Path(EXAMPLES_PATH / "example01.txt"), 35332647),
        (Path(INPUTS_PATH / "day05.txt"), 40180768),
    ],
)
def test_part2(input_path: Path, expected: int) -> None:
    """"""
    available_buttons: list[str] = input_path.read_text(encoding="UTF-8").splitlines()
    assert part2(available_buttons) == expected
