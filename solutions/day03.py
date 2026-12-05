from pathlib import Path


PUZZLE_PATH = Path("./inputs/day03.txt")
TREE = "#"


def part1(forest_map: list[str]) -> int:
    """Count squares formed by trees in the forest."""
    square_count = 0
    rows = len(forest_map)

    # Iterate rows of the map
    for i in range(len(forest_map)):
        cols = len(forest_map[i])
        # Iterate the columns of the map to find trees
        for j in range(len(forest_map[i])):
            if forest_map[i][j] != TREE:
                continue

            # Once in a tree search for the next one in the row
            max_size = min(rows - i, cols - j)
            for k in range(1, max_size):
                if (
                    forest_map[i][j + k] == TREE
                    and forest_map[i + k][j] == TREE
                    and forest_map[i + k][j + k] == TREE
                ):
                    square_count += 1

    return square_count


def main() -> None:
    """Run puzzle."""
    data = PUZZLE_PATH.read_text().splitlines()

    print(f"Number of found squares is: {part1(data)}")


if __name__ == "__main__":
    main()
