from collections import defaultdict
from typing import Any
from ..utils.day import Day
from ..utils import aoc
from copy import deepcopy

class Day09(Day):

    def get_grid_points(self, grid: aoc.Matrix) -> int:
        result = 0
        for c in grid.yield_coordinate():
            value = grid.get_coordinate(c, "")
            points = 0
            if value != ".":
                if value == "|":
                    points = 2
                if value == "-":
                    points = 3
                if value == "F":
                    points = 5
                if value == "7":
                    points = 7
                if value == "L":
                    points = 11
                if value == "J":
                    points = 13

            result += points * (1 + c.i + c.j * 1000)

        return result

    def get_possible_values(self, grid: aoc.Matrix, c: aoc.Coordinate) -> set[str]:
        value_c = grid.get_coordinate(c)
        if value_c != ".":
            return set()

        left = grid.get_coordinate(c + aoc.L, "")
        right = grid.get_coordinate(c + aoc.R, "")
        up = grid.get_coordinate(c + aoc.U, "")
        down = grid.get_coordinate(c + aoc.D, "")

        left_has_connection = left == "F" or left == "L" or left == "-"
        right_has_connection = right == "7" or right == "J" or right == "-"
        up_has_connection = up == "F" or up == "7" or up == "|"
        down_has_connection = down == "L" or down == "J" or down == "|"

        left_is_blocked = not left_has_connection and left != "."
        right_is_blocked = not right_has_connection and right !=  "."
        up_is_blocked = not up_has_connection and up != "."
        down_is_blocked = not down_has_connection and down != "."

        values = set(["7", "J", "L", "F", "|", "-"])

        if left_has_connection:
            values.difference_update(["F", "L", "|"])
        if left_is_blocked:
            values.difference_update(["7", "J", "-"])

        if right_has_connection:
            values.difference_update(["7", "J", "|"])
        if right_is_blocked:
            values.difference_update(["F", "L", "-"])

        if up_has_connection:
            values.difference_update(["F", "7", "-"])
        if up_is_blocked:
            values.difference_update(["L", "J", "|"])

        if down_has_connection:
            values.difference_update(["L", "J", "-"])
        if down_is_blocked:
            values.difference_update(["F", "7", "|"])

        return values


    def fill_grid(self, grid: aoc.Matrix) -> tuple[aoc.Matrix, dict[aoc.Coordinate, set[str]]]:
        while True:
            alternatives = defaultdict(set[str])
            filled_any = False

            for c in grid.yield_coordinate():
                if grid.get_coordinate(c) != ".":
                    continue

                values = self.get_possible_values(grid, c)

                if len(values) == 1:
                    grid.set_coordinate(c, values.pop())
                    filled_any = True
                else:
                    alternatives[c] = values

            if len(alternatives) == 0 or not filled_any:
                return grid, alternatives

    def has_loop(self, grid: aoc.Matrix) -> int:
        pipes = {}

        for c in grid.yield_coordinate():
            value = grid.get_coordinate(c, "")

            if value == "|":
                pipes[c] = [c + aoc.U, c + aoc.D]
            if value == "-":
                pipes[c] = [c + aoc.L, c + aoc.R]
            if value == "F":
                pipes[c] = [c + aoc.D, c + aoc.R]
            if value == "7":
                pipes[c] = [c + aoc.D, c + aoc.L]
            if value == "L":
                pipes[c] = [c + aoc.U, c + aoc.R]
            if value == "J":
                pipes[c] = [c + aoc.U, c + aoc.L]

        visited = set()

        for start in pipes:
            if start in visited:
                continue

            pending = [start]
            visited.add(start)
            loop_size = 0
            is_closed = True

            while len(pending) > 0:
                c = pending.pop()
                loop_size += 1

                for neighbor in pipes[c]:
                    if neighbor not in pipes:
                        is_closed = False
                        continue

                    if c not in pipes[neighbor]:
                        is_closed = False
                        continue

                    if neighbor in visited:
                        continue

                    visited.add(neighbor)
                    pending.append(neighbor)

            if is_closed:
                return loop_size

        return 0

    def complete_grid(
        self,
        grid: aoc.Matrix,
        alternatives: dict[aoc.Coordinate, set[str]],
    ) -> aoc.Matrix | None:

        loop_size = self.has_loop(grid)

        if loop_size > 0:
            if loop_size == self.number_of_required_tiles:
                return grid
            return None

        if len(alternatives) == 0:
            return None

        c = min(alternatives, key=lambda coordinate: len(alternatives[coordinate]))

        for value in sorted(alternatives[c]):
            new_grid = deepcopy(grid)
            new_grid.set_coordinate(c, value)
            new_grid, new_alternatives = self.fill_grid(new_grid)

            if result := self.complete_grid(new_grid, new_alternatives):
                return result

        return None


    def day(self, _input: str) -> Any:
        grid = aoc.matrix_from_input(_input)
        grid, alternatives = self.fill_grid(grid)
        self.ans1 = self.get_grid_points(grid)

        self.number_of_required_tiles = 0
        for c in grid.yield_coordinate():
            if grid.get_coordinate(c) != "#":
                self.number_of_required_tiles += 1

        grid = self.complete_grid(grid, alternatives)
        assert grid is not None
        self.ans2 = self.get_grid_points(grid)
        return (self.ans1, self.ans2)

