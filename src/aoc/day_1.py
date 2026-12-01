from collections import Counter

from aoc.config import get_input_map


def product(*numbers: float) -> float:
    prod: float | None = None
    for number in numbers:
        if prod is None:
            prod = number
        else:
            prod *= number
    if prod is None:
        raise ValueError("no numbers provided")
    return prod


def main() -> None:
    input_lines = get_input_map(1, int)
    counter = Counter(input_lines)
    by_count = counter.most_common()
    most_common = product(*(top[0] for top in by_count[:3]))
    print("Most common: ", most_common)
    least_common =product(*(sub[0] for sub in by_count[-3:]))
    print("Least common: ", least_common)


if __name__ == "__main__":
    main()
