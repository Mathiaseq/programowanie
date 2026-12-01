"""Zapis i odczyt punktow wykresu w formacie CSV."""

import csv
import math
from dataclasses import dataclass
from pathlib import Path

from cosinus import CosinusFunction


@dataclass(frozen=True)
class PlotData:
    """Dane wykresu odczytane z pliku."""

    function: CosinusFunction
    points: list[tuple[float, float]]


class CsvDataRepository:
    """Obsluguje plik CSV zawierajacy opis funkcji oraz punkty x,y."""

    def save(
        self,
        path: Path,
        function: CosinusFunction,
        start: float,
        end: float,
        point_count: int,
    ) -> None:
        """Generuje rownomiernie rozmieszczone punkty i zapisuje je do CSV."""
        if point_count < 2:
            raise ValueError("Liczba punktow musi wynosic co najmniej 2.")
        if not math.isfinite(start) or not math.isfinite(end) or start >= end:
            raise ValueError("Nieprawidlowy przedzial argumentow x.")

        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as file:
            file.write("# funkcja=cosinus\n")
            file.write(f"# a={function.a:.17g}\n")
            file.write(f"# b={function.b:.17g}\n")
            file.write(f"# c={function.c:.17g}\n")
            file.write(f"# d={function.d:.17g}\n")
            writer = csv.writer(file)
            writer.writerow(("x", "y"))
            for index in range(point_count):
                x = start + (end - start) * index / (point_count - 1)
                writer.writerow((f"{x:.17g}", f"{function.calculate(x):.17g}"))

    def load(self, path: Path) -> PlotData:
        """Odczytuje plik CSV i sprawdza jego naglowek oraz wartosci."""
        if not path.is_file():
            raise FileNotFoundError(f"Nie znaleziono pliku z danymi: {path}")

        metadata: dict[str, str] = {}
        points: list[tuple[float, float]] = []
        header_found = False

        try:
            with path.open("r", newline="", encoding="utf-8-sig") as file:
                for line_number, line in enumerate(file, start=1):
                    if not line.strip():
                        continue
                    if line.lstrip().startswith("#"):
                        self._read_metadata_line(line, line_number, metadata)
                        continue

                    row = next(csv.reader([line]))
                    if not header_found:
                        if [column.strip().lower() for column in row] != ["x", "y"]:
                            raise ValueError(
                                f"Wiersz {line_number}: oczekiwany naglowek 'x,y'."
                            )
                        header_found = True
                        continue

                    if len(row) != 2:
                        raise ValueError(
                            f"Wiersz {line_number}: oczekiwano dwoch wartosci x,y."
                        )
                    try:
                        x, y = (float(value.strip()) for value in row)
                    except ValueError as error:
                        raise ValueError(
                            f"Wiersz {line_number}: x i y musza byc liczbami."
                        ) from error
                    if not math.isfinite(x) or not math.isfinite(y):
                        raise ValueError(
                            f"Wiersz {line_number}: x i y musza byc skonczonymi liczbami."
                        )
                    points.append((x, y))
        except csv.Error as error:
            raise ValueError(f"Niepoprawny format CSV: {error}") from error

        if not header_found:
            raise ValueError("Plik nie zawiera naglowka CSV 'x,y'.")
        if len(points) < 2:
            raise ValueError("Plik musi zawierac co najmniej dwa poprawne punkty.")
        if any(points[i][0] >= points[i + 1][0] for i in range(len(points) - 1)):
            raise ValueError("Wartosci x musza byc ulozone rosnaco i bez powtorzen.")

        required = ("funkcja", "a", "b", "c", "d")
        missing = [key for key in required if key not in metadata]
        if missing:
            raise ValueError("Brak metadanych w pliku: " + ", ".join(missing))
        if metadata["funkcja"].lower() != "cosinus":
            raise ValueError("Plik nie opisuje obslugiwanej funkcji cosinus.")
        try:
            function = CosinusFunction(
                a=float(metadata["a"]),
                b=float(metadata["b"]),
                c=float(metadata["c"]),
                d=float(metadata["d"]),
            )
        except ValueError as error:
            raise ValueError("Niepoprawne wspolczynniki funkcji w pliku.") from error

        for index, (x, y) in enumerate(points, start=1):
            expected_y = function.calculate(x)
            if not math.isclose(y, expected_y, rel_tol=1e-9, abs_tol=1e-9):
                raise ValueError(
                    f"Punkt danych nr {index} nie zgadza sie z podana funkcja cosinus."
                )

        return PlotData(function=function, points=points)

    @staticmethod
    def _read_metadata_line(
        line: str, line_number: int, metadata: dict[str, str]
    ) -> None:
        content = line.lstrip()[1:].strip()
        if "=" not in content:
            raise ValueError(f"Wiersz {line_number}: niepoprawne metadane.")
        key, value = content.split("=", 1)
        key = key.strip().lower()
        if key in metadata:
            raise ValueError(f"Wiersz {line_number}: powtorzone metadane '{key}'.")
        metadata[key] = value.strip()
