from typing import Any
from ..utils.day import Day
from itertools import product
from collections import deque
import re

class Button:
    def apply(self, input: int) -> int:
        raise NotImplementedError


class Add(Button):
    def __init__(self, value: int):
        self.value = value

    def apply(self, input: int) -> int:
        return int(str(input) + str(self.value))


class Mul(Button):
    def __init__(self, value: int):
        self.value = value

    def apply(self, input: int) -> int:
        return input * self.value


class Div(Button):
    def __init__(self, value: int):
        self.value = value

    def apply(self, input: int) -> int:
        return input // self.value


class Switch(Button):
    def __init__(self, old: int, new: int):
        self.old = old
        self.new = new

    def apply(self, input: int) -> int:
        return int(str(input).replace(str(self.old), str(self.new)))


class Oct(Button):
    def apply(self, input: int) -> int:
        return int(oct(input)[2:])


class Bksp(Button):
    def apply(self, input: int) -> int:
        return input // 10


class Day05(Day):

    def parse_input(self, input: str) -> list[Button]:
        buttons = []

        for token in re.findall(r"\[([^\]]+)\]", input):
            if token.startswith("*"):
                buttons.append(Mul(int(token[1:])))
            elif token.startswith("/"):
                buttons.append(Div(int(token[1:])))
            elif "->" in token:
                old, new = map(int, token.split("->"))
                buttons.append(Switch(old, new))
            elif token == "oct":
                buttons.append(Oct())
            elif token == "bksp":
                buttons.append(Bksp())
            else:
                buttons.append(Add(int(token)))

        return buttons

    def day(self, _input: str) -> Any:

        buttons = self.parse_input(_input)
        found = set()

        for buttons_ss in list(product(buttons, repeat=3)):
            start = 0
            for button in buttons_ss:
                start = button.apply(start)
            found.add(start)
            self.ans1 = sum(found)

        found, queue = set(), deque([0])

        while queue:
            current = queue.popleft()

            for button in buttons:
                next = button.apply(current)
                if next <= 9999 and next not in found:
                    found.add(next)
                    queue.append(next)
                    self.ans2 = sum(found)

        return (self.ans1, self.ans2)

