import math

from collections import Counter
from pathlib import Path


def parse_numbers(text: str) -> list[int]:
    return [int(token) for token in text.split()]

def top_n_product(nums: list[int], n: int =3) -> int:
    top = Counter(nums).most_common(n=n)
    return math.prod(item for item, _ in top)

def bottom_n_product(nums: list[int], n: int =3) -> int:
    bottom = Counter(nums).most_common()[-n:]
    return math.prod(item for item, _ in bottom)

if __name__ == '__main__':
    data_path = Path('data/day1.txt')
    nums = parse_numbers(data_path.read_text())
    # Part 1
    print(f"Part 1: {top_n_product(nums=nums)}")
    # Part 2
    print(f"Part 2: {bottom_n_product(nums=nums)}")
