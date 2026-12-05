from collections.abc import Iterable

from aoc.config import get_input_characters

WAYPOINTS = "roygbv"


def walk(from_char: str, to_char: str) -> int:
    """Walk from_char to_char and return the walked distance."""
    start_pos = WAYPOINTS.index(from_char)
    end_pos = WAYPOINTS.index(to_char)
    if end_pos <= start_pos:
        end_pos += len(WAYPOINTS)
    return end_pos - start_pos


def waypoints_from_char(from_char: str) -> list[str]:
    char_index = WAYPOINTS.index(from_char)
    return list(WAYPOINTS[char_index:] + WAYPOINTS[:char_index])


def find_most_distant(from_char: str, options: Iterable[str] | None = None) -> str:
    if not options or from_char in options:
        return from_char
    waypoints = waypoints_from_char(from_char)
    waypoints.reverse()
    for candidate in waypoints:
        if candidate in options:
            return candidate
    raise RuntimeError("no candidate suitable from the options")


def rearrange(input_chars: list[str]) -> list[str]:
    current = WAYPOINTS[0]
    input_chars = input_chars.copy()
    rearranged = list[str]()
    while input_chars:
        options = set(input_chars)
        most_distant = find_most_distant(current, options)
        input_chars.remove(most_distant)
        rearranged.append(most_distant)
        current = most_distant
    return rearranged


def follow_program(input_chars: Iterable[str], start_char: str) -> int:
    current = start_char
    distance = 0
    for input_char in input_chars:
        distance += walk(current, input_char)
        current = input_char
    return distance


def main() -> None:
    input_chars = get_input_characters(day=2)
    distance = follow_program(input_chars, WAYPOINTS[0])
    print(f"Total distance: {distance}")
    rearranged = rearrange(input_chars)
    distance = follow_program(rearranged, WAYPOINTS[0])
    print(f"Total distance (rearranged): {distance}")
    print(len(rearranged), len(input_chars))


if __name__ == "__main__":
    main()
