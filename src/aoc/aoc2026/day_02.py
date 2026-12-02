from typing import Any, Counter
from ..utils.day import Day
from ..utils import aoc

class Day02(Day):

    def step(self, fr: str, to: str) -> int:
        sequence = "roygbv"
        return ((sequence.index(to) - sequence.index(fr)) % len(sequence)) or len(sequence)


    def day(self, _input: str) -> Any:
        program = []
        for line in aoc.yield_line(_input):
            program = aoc.str_to_list_char(line)
        counter = dict(Counter(program))

        prev_letter = "r"
        for c in program:
            self.ans1 += self.step(prev_letter, c)
            prev_letter = c

        prev_letter = "r"
        for letter in set(['r', 'v', 'b', 'g', 'y', 'o']) & set(counter.keys()):
            self.ans2 += self.step(fr=prev_letter, to=letter) + 6 * (counter[letter] - 1)
            prev_letter = letter

        return (self.ans1, self.ans2)
