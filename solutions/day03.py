"""AoC - Day 3"""

from pathlib import Path


PUZZLE_PATH = Path("./inputs/day03.txt")
TREE = "#"


def find_all(s, c):
    """Helper function to find all occurrences of substring c in string s"""
    idx = s.find(c)
    while idx != -1:
        yield idx
        idx = s.find(c, idx + 1)


def poor_performance(forest_map: list, tree: str) -> int:
    """Count squares formed by trees in the forest."""
    square_count = 0
    rows = len(forest_map)

    # Iterate rows of the map
    for i in range(len(forest_map)):
        cols = len(forest_map[i])
        # Iterate the columns of the map to find trees
        for j in range(len(forest_map[i])):
            if forest_map[i][j] != tree:
                continue

            # Once in a tree search for the next one in the row
            max_size = min(rows - i, cols - j)
            for k in range(1, max_size):
                if (
                    forest_map[i][j + k] == tree
                    and forest_map[i + k][j] == tree
                    and forest_map[i + k][j + k] == tree
                ):
                    square_count += 1

    return square_count


def find_squares_from_tree_in_row(
    forest_map: list, tree_row: int, tree_column: int, found_trees: list, tree: str
) -> int:
    """Find all squares from a specific tree in the row."""
    found_squares = 0

    # From the provided row and column, if there are trees ahead, check if they form a square
    # So we don't have to iterate from each found tree, but from the desired one
    # In .###. We have found_trees = [1, 2, 3]
    # We start forming squares from the tree in column 1
    # and we need to check if we're able to form a square
    # with the tree in column 2 and/or the tree in column 3
    # In the same way, when we check from tree in c2, we only need to check with square in column 3

    starting_tree_index = found_trees.index(tree_column)

    for next_tree in found_trees[starting_tree_index + 1 :]:
        # We need to find the next tree to evaluate (the one in column 2)
        delta = next_tree - tree_column

        if tree_row + delta >= len(forest_map):
            continue

        if tree_column + delta >= len(forest_map[tree_row]):
            continue

        if delta > 0:
            if (
                forest_map[tree_row][tree_column + delta] == tree
                and forest_map[tree_row + delta][tree_column] == tree
                and forest_map[tree_row + delta][tree_column + delta] == tree
            ):
                found_squares += 1

    return found_squares


def find_squares_for_row(
    forest_map: list, initial_row: int, found_trees: list, tree: str
) -> int:
    """Find all specific squares from a row."""
    found_squares = 0

    # For each tree in the row (minus the last one)
    for t in found_trees[:-1]:
        found_squares += find_squares_from_tree_in_row(
            forest_map, initial_row, t, found_trees, tree
        )

    return found_squares


def improved_attempt(forest_map: list, tree: str) -> int:
    """Newer method."""
    square_count = 0

    # For each row of the map
    for i in range(0, len(forest_map)):
        row_trees = list(find_all(forest_map[i], TREE))
        # If there are more than one tree
        if len(row_trees) > 1:
            square_count += find_squares_for_row(forest_map, i, row_trees, tree)

    return square_count


def part1(forest_map: list) -> int:
    """Part 1"""

    # return poor_performance(forest_map, TREE)
    return improved_attempt(forest_map, TREE)


def main() -> None:
    """Run puzzle."""
    data = PUZZLE_PATH.read_text(encoding="UTF-8").splitlines()

    print(f"Number of found squares is: {part1(data)}")


if __name__ == "__main__":
    main()
