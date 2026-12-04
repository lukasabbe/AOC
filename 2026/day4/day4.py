from itertools import product
import re

COLORS = "roygbv"

class BarCode:
    def __init__(self, barcode: str) -> None:
        self._barcode = barcode
    def get_char_list(self) -> list[str]:
        return list(self._barcode)

    def get_pattern(self) -> list[str]:
        if("?" not in self._barcode):
            return self._get_pattern(self._barcode)
        else:
            template = self._barcode.replace("?", "{}")
            count = self._barcode.count("?")
            combs = [template.format(*combo) for combo in product(list(COLORS), repeat=count)]
            p = [self._get_pattern(c) for c in combs if self._get_pattern(c) != None]
            return min




    def _get_pattern(self, str: str):
        r = re.compile(r'^((.+?).*?)\1*\2$')
        m = r.match(str)
        return m.group(1) if m else None



def part1(barcodes: list[BarCode]):
    print(barcodes[2].get_pattern())
    for b in barcodes:
        b.get_pattern()
        pass

if __name__ == "__main__":
    barcodes = [BarCode(b.strip()) for b in open("day4/input.txt").readlines()]
    part1(barcodes)
