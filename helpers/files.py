"""Helper for file managing."""

import os
from pathlib import Path


def write_lines(output: list[str], path: Path) -> None:
    """"""
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        for line in output:
            f.write(f"{line}\n")
