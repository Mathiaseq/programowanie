"""Program do rysowania cosinusa na podstawie punktow wpisanych w konsoli."""

import argparse
import math
import sys
from pathlib import Path

from cosinus import CosinusFunction
from data_file import CsvDataRepository
from plotting import CosinusPlotter


def build_parser() -> argparse.ArgumentParser:
    """Tworzy parser argumentow programu."""
    parser = argparse.ArgumentParser(
        description="Pobiera argumenty x z konsoli, zapisuje je do CSV i tworzy wykres PDF."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("argumenty_cosinusa.csv"),
        help="CSV z argumentami x wpisanymi przez uzytkownika",
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=Path("punkty_cosinusa.csv"),
        help="plik wyjsciowy CSV z punktami x,y",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        default=Path("wykres_cosinusa.pdf"),
        help="plik wyjsciowy PDF",
    )
    parser.add_argument("--a", type=float, default=1.0, help="amplituda funkcji")
    parser.add_argument("--b", type=float, default=1.0, help="wspolczynnik przy x")
    parser.add_argument("--c", type=float, default=0.0, help="przesuniecie fazowe")
    parser.add_argument("--d", type=float, default=0.0, help="przesuniecie pionowe")
    return parser


def project_path(path: Path) -> Path:
    """Zamienia sciezke wzgledna na sciezke wzgledem folderu projektu."""
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent / path


def run(args: argparse.Namespace) -> None:
    """Pobiera x z konsoli, zapisuje i odczytuje CSV oraz tworzy wykres."""
    input_path = project_path(args.input)
    data_path = project_path(args.data)
    pdf_path = project_path(args.pdf)

    function = CosinusFunction(a=args.a, b=args.b, c=args.c, d=args.d)
    repository = CsvDataRepository()
    x_values = collect_x_values()
    repository.save_x_values(input_path, x_values)
    x_values = repository.load_x_values(input_path)
    repository.save_points(data_path, function, x_values)

    plot_data = repository.load(data_path)
    CosinusPlotter().save_pdf(plot_data, pdf_path)

    print(f"Odczytano {len(x_values)} argumentow x z pliku: {input_path}")
    print(f"Zapisano punkty (x, y) do pliku: {data_path}")
    print(f"Zapisano wykres do pliku PDF: {pdf_path}")
    print(f"Funkcja: {function.formula}")


def collect_x_values() -> list[float]:
    """Pobiera argumenty x jeden po drugim; pusty wiersz konczy wpisywanie."""
    print("Wpisuj argumenty x po jednym w wierszu.")
    print("Zakoncz pustym wierszem (wymagane sa co najmniej dwa punkty).")
    x_values: list[float] = []

    while True:
        entry = input(f"x[{len(x_values) + 1}] (Enter, aby zakonczyc): ").strip()
        if not entry:
            if len(x_values) >= 2:
                return x_values
            print("Wpisz jeszcze co najmniej dwa argumenty x.")
            continue

        try:
            x = float(entry)
        except ValueError:
            print("To nie jest poprawna liczba. Sprobuj ponownie.")
            continue
        if not math.isfinite(x):
            print("Wpisz skonczona liczbe.")
            continue
        if x_values and x <= x_values[-1]:
            print("Kazdy kolejny argument x musi byc wiekszy od poprzedniego.")
            continue
        x_values.append(x)


def main() -> int:
    """Punkt wejscia programu."""
    args = build_parser().parse_args()
    try:
        run(args)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Blad: {error}", file=sys.stderr)
        return 1
    except EOFError:
        print("Blad: zakonczono wejscie przed wpisaniem punktow.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
