from collections import defaultdict
from typing import Any
from ..utils.day import Day
from ..utils import aoc

class Day01(Day):

    def day(self, _input: str) -> Any:
        counters = defaultdict(int)
        for line in aoc.yield_line(_input):
            counters[int(line)] += 1

        values = sorted(counters.values(), reverse=True)

        self.ans1, self.ans2 = 1, 1

        for key, value in counters.items():
            self.ans1 *= key if value in values[0:3] else 1
            self.ans2 *= key if value in values[-3:] else 1

        return (self.ans1, self.ans2)

