from collections import Counter
import heapq
from math import prod
from pathlib import Path


PUZZLE_PATH = Path("./inputs/day01.txt")


def count_containers(lines: list[str]) -> Counter[int]:
    return Counter(int(line) for line in lines)


def get_top_containers(containers: Counter[int], n: int = 3):
    return heapq.nlargest(n, containers.items(), key=lambda item: item[1])


def get_bottom_containers(containers: Counter[int], n: int = 3):
    return heapq.nsmallest(n, containers.items(), key=lambda item: item[1])


def multiply_container_ids(containers: list[tuple[int, int]]) -> int:
    """Multiply the IDs of the selected containers."""
    return prod(container_id for container_id, _ in containers)


def part1(containers: Counter[int]) -> int:
    """Calculate the product of the IDs of the top 3 containers."""
    return multiply_container_ids(get_top_containers(containers))


def part2(containers: Counter[int]) -> int:
    """Calculate the product of the IDs of the bottom 3 containers."""
    return multiply_container_ids(get_bottom_containers(containers))


def main() -> None:
    """Run the program."""

    lines = PUZZLE_PATH.read_text().splitlines()
    containers = count_containers(lines)

    print(
        f"[Part 1] Multiplication of the ID's of top 3 appearing containers: {part1(containers)}"
    )
    print(
        f"[Part 2] Multiplication of the ID's of bottom 3 appearing containers: {part2(containers)}"
    )


if __name__ == "__main__":
    main()
