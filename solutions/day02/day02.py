from collections import Counter
from pathlib import Path


PUZZLE_PATH = Path("./inputs/day02.txt")

WAYPOINT_PATTERN = "roygbv"
MAX_DISTANCE_ORDER = "rvbgyo"


def calculate_distance(program: str) -> int:
    # Waypoints follow a repeating roygbv pattern
    # To ensure we always have enough waypoints to consume
    # A string containing the pattern * number of instructions is createad
    points = WAYPOINT_PATTERN * (len(program) + 1)

    # We start from the beginning
    current_position = 0

    # We find the next waypoint that is not the current one (hence the +1)
    for w in program:
        current_position = points.find(w, current_position + 1)

    return current_position


def part1(program: str) -> int:
    """Run the program."""
    return calculate_distance(program)


def part2(program: str) -> None:
    """Run the program."""
    # Rearrange the sequence to travel the farthers distance

    # From red orange is 1 wp away, yellow is 2 wps away... and so on until red, which is 6 wps away
    # The furthest wp from red is red, then violet... following rvbgyo
    # So the furthest from a node is the same node, then the wp before it
    # The program always starts from a red waypoint
    # So the solution is running all instructions
    # Then the same for each wp following violet, blue, green, yellow and orangeorder

    counts = Counter(program)

    optimized_program = "".join(waypoint * counts[waypoint] for waypoint in MAX_DISTANCE_ORDER)

    return calculate_distance(optimized_program)


def main() -> None:
    """Run puzzle."""
    program = PUZZLE_PATH.read_text().strip()

    # Part 1 - Distance travelled
    distance_travelled = part1(program)
    print(f"[Day02/Part1] Distance travelled: {distance_travelled}")

    # Part 2 - Optmize for max. distance travelled
    distance_travelled = part2(program)
    print(f"[Day02/Part2] Optimized distance travelled: {distance_travelled}")


if __name__ == "__main__":
    main()
