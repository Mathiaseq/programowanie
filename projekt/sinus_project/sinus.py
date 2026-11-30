"""Definicje funkcji matematycznych uzywanych przez program."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class MathFunction(ABC):
    """Abstrakcyjna klasa bazowa dla funkcji matematycznych."""

    @property
    @abstractmethod
    def formula(self) -> str:
        """Zwraca opis wzoru funkcji."""

    @abstractmethod
    def calculate(self, x: float) -> float:
        """Oblicza wartosc funkcji dla argumentu x."""


@dataclass(frozen=True)
class SinusFunction(MathFunction):
    """Funkcja postaci y = a * sin(b*x + c) + d."""

    a: float = 1.0
    b: float = 1.0
    c: float = 0.0
    d: float = 0.0

    def __post_init__(self) -> None:
        for name, value in (("a", self.a), ("b", self.b),
                            ("c", self.c), ("d", self.d)):
            if not math.isfinite(value):
                raise ValueError(f"Wspolczynnik {name} musi byc skonczona liczba.")

    @property
    def formula(self) -> str:
        return f"y = {self.a:g} * sin({self.b:g} * x + {self.c:g}) + {self.d:g}"

    def calculate(self, x: float) -> float:
        return self.a * math.sin(self.b * x + self.c) + self.d
