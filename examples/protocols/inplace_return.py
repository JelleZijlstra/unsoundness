"""Augmented assignment can change the type without mutating anything.

The protocol only declares __add__, so both mypy and Pyright infer
Box[str] after +=. At runtime Python calls Box.__iadd__ instead and
rebinds box to a fresh Box[int]. The original box still holds "".
"""

from __future__ import annotations

from typing import Protocol


class Box[T]:
    def __init__(self, value: T) -> None:
        self.value: T = value

    def __add__(self, n: int) -> Box[T]:
        return self

    def __iadd__(self, n: int) -> Box[int]:
        return Box(n)


class AddsToTextBox(Protocol):
    def __add__(self, n: int) -> Box[str]: ...


def _add(box: AddsToTextBox, x: int) -> str:
    box += x
    return box.value


def func(x: int) -> str:
    return _add(Box[str](""), x)
