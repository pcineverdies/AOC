from typing import Any
from ..utils.day import Day
from ..utils import aoc
import re
import numpy as np

class Day07(Day):

    def day(self, _input: str) -> Any:
        rules: list[list] = []
        names = set()

        for line in aoc.yield_line(_input):

            if match := re.compile(r"(\w+) is at ([+-]?\d+),([+-]?\d+)").fullmatch(line):
                name, i, j = match.groups()
                rules.append(["AT", name, aoc.Coordinate(int(i), int(j))])

            elif match := re.compile(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)").fullmatch(line):
                name, offset_i, offset_j, reference = match.groups()
                rules.append(["FROM", name, aoc.Coordinate(int(offset_i), int(offset_j)), reference])

            elif match := re.compile(r"(\w+) (?:is )?between (\w+) and (\w+)").fullmatch(line):
                name, left, right = match.groups()
                rules.append(["BETWEEN", name, left, right])

            names.update(set([x for x in rules[-1][1:] if type(x) is str]))

        index_names = {name: i for i, name in enumerate(names)}
        coefficients, rhs = np.zeros((len(rules), len(names))), np.zeros((len(rules), 2))

        for rule_index, rule in enumerate(rules):
            if rule[0] == "AT":
                coefficients[rule_index, index_names[rule[1]]] = 1
                rhs[rule_index] = rule[2].to_tuple()

            elif rule[0] == "FROM":
                coefficients[rule_index, index_names[rule[1]]] =  1
                coefficients[rule_index, index_names[rule[3]]] = -1
                rhs[rule_index] = rule[2].to_tuple()

            elif rule[0] == "BETWEEN":
                coefficients[rule_index, index_names[rule[1]]] =  2
                coefficients[rule_index, index_names[rule[2]]] = -1
                coefficients[rule_index, index_names[rule[3]]] = -1

        solution, *_ = np.linalg.lstsq(coefficients, rhs)
        self.ans1 = aoc.Coordinate(round(solution[index_names["SHOVEL"]][0]), round(solution[index_names["SHOVEL"]][1]))
        self.ans2 = aoc.Coordinate(round(solution[index_names["X"]][0]), round(solution[index_names["X"]][1]))

        return (self.ans1, self.ans2)

