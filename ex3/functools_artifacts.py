import functools
import operator
from typing import Any, Callable


def spell_reducer(seplls: list[int], operation: str) -> int:
    if not spells:
        return 0

    ops = {
        "add": opeartor.add,
        "multiplier": operator.mul,
        "min": min,
        "max": max,
    }
    if operation not in ops:
        raise ValueError(f"Uknown opearion: {operation}")
    return functools.reduce(ops[operation], spells)

def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    pass


def memorized_fibonacci(n: int) -> int:
    pass


def spell_dispatcher() -> Callable[[Any], str]:
    pass


def main():
    pass


if __name__ == "__main__":
    main()
