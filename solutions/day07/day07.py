"""AoC - Day 07"""

from pathlib import Path

from solutions.day07.coordinates_map import Coordinate, CoordinatesMap


PUZZLE_PATH = Path("./inputs/day07.txt")


def part1(instructions: list[str]) -> Coordinate:
    """Resolve part1."""
    coordinates_map = CoordinatesMap()
    coordinates_map.populate_coords(instructions)
    return coordinates_map.find_coordinate("SHOVEL")


def part2(instructions: list[str]):
    """Resolve part2."""
    coordinates_map = CoordinatesMap()
    coordinates_map.populate_coords(instructions)
    return coordinates_map.find_coordinate("X")


def main() -> None:
    """Run puzzle."""
    instructions: list[str] = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()

    # Part 1
    result = part1(instructions)
    print(f"{result.name} is located at: {result.north_value},{result.west_value}.")

    # Part 2
    result = part2(instructions)
    print(f"{result.name} is located at: {result.north_value},{result.west_value}.")


if __name__ == "__main__":
    main()
