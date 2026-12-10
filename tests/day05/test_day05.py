from pathlib import Path

import pytest

from solutions.day05.helper import generate_variations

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
