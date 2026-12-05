from collections.abc import Iterable

import pytest

from aoc.day_2 import WAYPOINTS, follow_program, rearrange


@pytest.mark.parametrize(
    ("input_seq", "expected"), [("rybryb", "rrbbyy"), ("vrvbvg", "rvvvbg")]
)
def test_rearrange(input_seq: Iterable[str], expected: Iterable[str]) -> None:
    assert list(rearrange(list(input_seq))) == list(expected)


@pytest.mark.parametrize(("input_seq", "expected"), [("vrvbvg", 33), ("rybryb", 32), ("groovyyoyo", 55)])
def test_rearranged_distance(input_seq: Iterable[str], expected: int) -> None:
    rearranged = rearrange(list(input_seq))
    assert follow_program(rearranged, WAYPOINTS[0]) == expected

