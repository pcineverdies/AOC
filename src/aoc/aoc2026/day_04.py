from typing import Any
from ..utils.day import Day
from ..utils import aoc

class Day04(Day):

    def run_on_barcode(self, barcode) -> int:
        for len_instruction in range(1, len(barcode) + 1):

            temp_barcode, j = list(barcode), 0
            temp_barcode += ["?"] * (-len(temp_barcode) % len_instruction)

            while j < len(barcode):

                temp_barcode[j] = temp_barcode[j % len_instruction] if temp_barcode[j] == "?" else temp_barcode[j]
                temp_barcode[j % len_instruction] = temp_barcode[j] if temp_barcode[j % len_instruction] == "?" else temp_barcode[j % len_instruction]
                j = len(barcode) + 1 if temp_barcode[j] != temp_barcode[j % len_instruction] else j + 1

            if j == len(barcode):
                return len_instruction

        assert False

    def day(self, _input: str) -> Any:
        full_barcode = []
        for line in aoc.yield_line(_input):
            barcode = aoc.str_to_list_char(line)
            full_barcode += barcode
            self.ans1 += self.run_on_barcode(barcode)

        self.ans2 = self.run_on_barcode(full_barcode)

        return (self.ans1, self.ans2)
