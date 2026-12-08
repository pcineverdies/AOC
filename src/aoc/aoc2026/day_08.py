from typing import Any
from ..utils.day import Day
from ..utils import aoc

class Day08(Day):

    def get_password(self, seed: str, password_start: int, password_length: int) -> str:
        password = ""

        for needed_index in range(password_start - 1, password_start + password_length - 1):
            which_iteration, current_length = 1, len(seed)

            while needed_index >= current_length:
                current_length, which_iteration = current_length + which_iteration, which_iteration + 1

            which_iteration, current_index = which_iteration - 1, needed_index

            while current_index >= len(seed):
                start_slice = current_length - which_iteration
                current_index = 2 * which_iteration - 2 - current_index + start_slice if start_slice <= current_index < current_length else current_index
                current_length, which_iteration = start_slice, which_iteration - 1

            password += seed[current_index]

        return password


    def day(self, _input: str) -> Any:
        lines = aoc.yield_line(_input)
        seed = next(lines).removeprefix("Seed: ").rstrip("\\")
        password_start = int(next(lines).removeprefix("Password start: ").rstrip("\\"))
        password_length = int(next(lines).removeprefix("Password length: ").rstrip("\\"))
        self.ans1 = self.get_password(seed, password_start, password_length)
        self.ans2 = self.get_password(seed, password_start + 100000000000000, password_length)
        return (self.ans1, self.ans2)
