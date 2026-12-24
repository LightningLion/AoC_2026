"""Coordinate class"""

from __future__ import annotations

import re

REGEX_COORDS = re.compile(r"at ([+-]?\d+),([+-]?\d+)")
REGEX_BETWEEN = re.compile(r"between ([A-Z]+) and ([A-Z]+)")
REGEX_FROM = re.compile(r"([+-]\d+),([+-]\d+) from ([A-Z]+)")


class CoordinatesMap:
    """Class for performing operations on the map"""

    def __init__(self):
        self.coords_dict: dict[str, Coordinate] = {}

    def populate_coords(self, instructions: list[str]):
        """Populate coordinates from the instruction."""
        for instruction in instructions:
            parts = instruction.split(" is ")
            name = parts[0]
            operation = parts[1]
            self.coords_dict[name] = Coordinate(name, operation)

    def find_coordinate(self, coord_name: str) -> Coordinate:
        """Find the location of an specific coordinate."""
        coords_stack = []
        coords_stack.append(self.coords_dict[coord_name])

        while coords_stack:
            coord_to_process: Coordinate = coords_stack[-1]

            located, dependencies = coord_to_process.process_instruction(self.coords_dict)
            if located:
                coords_stack.pop()
            else:
                for name in dependencies:
                    coords_stack.append(self.coords_dict[name])

        return self.coords_dict[coord_name]


class Coordinate:
    """Class for performing coordinates operations"""

    def __init__(self, name: str, instruction: str):
        self.name = name
        self.north_value: int | None = None
        self.west_value: int | None = None
        self.instruction: str = instruction
        self.depends_on: list[str] = []
        self.located: bool = False

    def process_instruction(self, coords_dict: dict[str, Coordinate]):
        """Process the instrion and try to find the coordinate location values.
        Returns (True, []) if the coordinate's values are located.
        Returns (False, list[str]) with the list containing the names of the coordinates it depends on.
        returns: bool, list[str]
        """
        if match := REGEX_COORDS.fullmatch(self.instruction):
            self.north_value = int(match.group(1))
            self.west_value = int(match.group(2))
            self.located = True

            return self.located, []

        elif match := REGEX_BETWEEN.fullmatch(self.instruction):
            coord1: Coordinate = coords_dict[match.group(1)]
            coord2: Coordinate = coords_dict[match.group(2)]

            return self.calculate_between(coord1, coord2, coords_dict)

        elif match := REGEX_FROM.fullmatch(self.instruction):
            coord1: Coordinate = coords_dict[match.group(3)]
            n_delta: int = int(match.group(1))
            w_delta: int = int(match.group(2))

            return self.calculate_from(coord1, n_delta, w_delta)

        else:
            raise ValueError("Instruction didn't match any of the available operations.")

    def calculate_between(self, coord1: Coordinate, coord2: Coordinate, coords_dict: dict[str, Coordinate]):
        """Calculate middle point between two coordinates."""
        if coord1.name in coords_dict and coord2.name in coords_dict:
            if coord1.located and coord2.located:
                self.north_value = (coord1.north_value + coord2.north_value) // 2
                self.west_value = (coord1.west_value + coord2.west_value) // 2

                self.located = True
                return True, []

            self.depends_on = []

            if not coord1.located:
                self.depends_on.append(coord1.name)

            if not coord2.located:
                self.depends_on.append(coord2.name)

            return False, self.depends_on

    def calculate_from(self, coord1: Coordinate, n_delta: int, w_delta: int):
        """Calculate location with coordinate and displacement."""
        if coord1.located:
            self.north_value = coord1.north_value + n_delta
            self.west_value = coord1.west_value + w_delta

            self.located = True
            return True, []

        else:
            self.depends_on = []
            self.depends_on.append(coord1.name)
            return False, self.depends_on
