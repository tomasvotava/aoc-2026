from collections.abc import Callable
from pathlib import Path

DEFAULT_INPUTS_DIR = Path(__file__).parent.parent.parent / "inputs"


def get_input_lines(day: int, inputs_dir: Path = DEFAULT_INPUTS_DIR) -> list[str]:
    return (inputs_dir / f"{day}.txt").read_text().splitlines()


def get_input_characters(day: int, inputs_dir: Path = DEFAULT_INPUTS_DIR) -> list[str]:
    return [
        
            char.strip()
            for char in (inputs_dir / f"{day}.txt").read_text()
            if char.strip()
        
    ]


def get_input_map[T](
    day: int, convert_using: Callable[[str], T], inputs_dir: Path = DEFAULT_INPUTS_DIR
) -> list[T]:
    return list(map(convert_using, get_input_lines(day=day, inputs_dir=inputs_dir)))
