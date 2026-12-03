from typing import Any
from ..utils.day import Day
from ..utils import aoc

class Day03(Day):

    def day(self, _input: str) -> Any:
        m = aoc.matrix_from_input(_input)
        squares = set()

        for i in range(m.rows):
            for j in range(m.columns):
                if m.get(i, j) == ".":
                    continue
                for dist_i in range(0, m.rows - i):
                    for dist_j in range(0, m.columns - j):
                        corners = (
                            aoc.Coordinate(i, j),
                            aoc.Coordinate(i + dist_i, j + dist_j),
                            aoc.Coordinate(i - dist_j, j + dist_i),
                            aoc.Coordinate(i - dist_j + dist_i, j + dist_i + dist_j),
                        )
                        if all(m.get_coordinate(c, "") == "#" for c in corners) and (dist_i + dist_j):
                            squares.add(frozenset(corners))
                            self.ans1 += (dist_i == 0)
                            self.ans2 = len(squares)

        return (self.ans1, self.ans2)

