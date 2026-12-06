from collections import defaultdict, deque
from itertools import product
from typing import Any
from ..utils.day import Day
from ..utils import aoc
from math import sqrt
import re

class Day06(Day):

    def get_all_distances(self, graph: dict[int, set], node: int) -> dict[int, int]:
        result = {node: 0}
        queue = deque([node])

        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in result:
                    result[neighbor] = result[node] + 1
                    queue.append(neighbor)

        return result

    def orient(self, c: aoc.Coordinate, swap: bool, sign_x: int, sign_y: int) -> aoc.Coordinate:
        return aoc.Coordinate((c.i if not swap else c.j) * sign_x, (c.j if not swap else c.i) * sign_y)

    def day(self, _input: str) -> Any:
        graph = defaultdict(set)

        for line in aoc.yield_line(_input):
            values = [int(n) for n in re.findall(r"\d+", line)]
            for x in values:
                if values[0] != x:
                    graph[values[0]].add(x)
                    graph[x].add(values[0])

        queue = deque()
        covered = set()
        distance_from_corner = {}
        max_distance = 0
        corners = list()

        for elem, connections in graph.items():
            if len(connections) == 2:
                distance_from_corner[elem] = 0
                corners.append(elem)
                queue.append(elem)

        while(len(queue)):
            elem = queue.popleft()
            covered.add(elem)
            current_dist = distance_from_corner[elem]
            for connection in graph[elem]:
                if connection not in distance_from_corner:
                    distance_from_corner[connection] = current_dist + 1
                    if connection not in covered:
                        if distance_from_corner[connection] > max_distance:
                            max_distance = distance_from_corner[connection]
                            self.ans1 = connection

                        queue.append(connection)

        size = int(sqrt(len(graph)))

        # https://www.reddit.com/r/adventofcode/comments/1ye7rmb/2026_day_6_untangling_visualization/
        distances_first_corner = self.get_all_distances(graph, corners[0])
        distances_second_corner = self.get_all_distances(graph, next(node for node in corners if distances_first_corner[node] == size - 1))
        matrix = aoc.Matrix(size, size, None)

        for node in graph:
            row = (distances_first_corner[node] - distances_second_corner[node] + size - 1) // 2
            col = distances_first_corner[node] - row
            matrix.set(row, col, node)

        coords = (matrix.find_value(1), matrix.find_value(2), matrix.find_value(3), matrix.find_value(2026))

        for swap, sign_x, sign_y in product([False, True], [-1, 1], [-1, 1]):
            coords_oriented = [self.orient(c, swap, sign_x, sign_y) for c in coords]
            offset = aoc.Coordinate(47, 30) - coords_oriented[0]

            if coords_oriented[1] + offset == aoc.Coordinate(29, 59) and coords_oriented[2] + offset == aoc.Coordinate(56, 35):
                self.ans2 = coords_oriented[3] + offset

        return (self.ans1, self.ans2)

