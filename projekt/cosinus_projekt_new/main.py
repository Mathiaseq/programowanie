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
        help="plik CSV z argumentami x wpisanymi przez użytkownika",
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=Path("punkty_cosinusa.csv"),
        help="plik wyjściowy CSV z punktami x,y",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        default=Path("wykres_cosinusa.pdf"),
        help="plik wyjściowy PDF",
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

    print("\nGotowe! Wykres cosinusa został utworzony.")
    print(f"  Twoje argumenty x:  {input_path}")
    print(f"  Punkty x i y:       {data_path}")
    print(f"  Wykres PDF:         {pdf_path}")
    print(f"  Użyty wzór:         {function.formula}")


def collect_x_values() -> list[float]:
    """Pobiera, sprawdza i potwierdza wpisane przez uzytkownika argumenty x."""
    while True:
        print("\n" + "=" * 58)
        print("  WYKRES FUNKCJI COSINUS")
        print("=" * 58)
        print("Podawaj argumenty x po jednym na raz.")
        print("Przykład: -3,14   (możesz użyć przecinka lub kropki)")
        print("Argumenty są w radianach i muszą rosnąć.")
        print("Wskazówka: wpisz 'cofnij', aby usunąć ostatni punkt.")
        print("Gdy skończysz, naciśnij Enter w pustym wierszu.\n")

        x_values: list[float] = []
        while True:
            entry = input(f"Punkt {len(x_values) + 1} — x: ").strip()
            command = entry.casefold()

            if command in {"cofnij", "usun", "undo"}:
                if x_values:
                    removed = x_values.pop()
                    print(f"Usunięto ostatni punkt (x = {removed:g}).")
                else:
                    print("Nie ma jeszcze punktu do usunięcia.")
                continue
            if command in {"koniec", "gotowe", "stop"} or not entry:
                if len(x_values) >= 2:
                    break
                print("Dodaj jeszcze co najmniej jeden punkt (minimum to 2).")
                continue
            if command in {"pomoc", "help", "?"}:
                print("Wpisz jedną liczbę x. Przykład: 0 lub 1,57.")
                print("Wpisz 'cofnij', aby usunąć ostatni punkt.")
                print("Pusta linia kończy wpisywanie (minimum 2 punkty).")
                continue

            normalized = entry.replace(",", ".") if "," in entry and "." not in entry else entry
            try:
                x = float(normalized)
            except ValueError:
                print("Nie rozpoznaję tej liczby. Spróbuj np. 1,5 albo -2.")
                continue
            if not math.isfinite(x):
                print("Podaj skończoną liczbę, np. 0 lub 2,5.")
                continue
            if x_values and x <= x_values[-1]:
                print(
                    f"Ten punkt musi być większy od poprzedniego "
                    f"(x = {x_values[-1]:g}). Spróbuj ponownie lub wpisz 'cofnij'."
                )
                continue
            x_values.append(x)
            print(f"  Dodano: x = {x:g} (razem punktow: {len(x_values)})")

        print("\nWpisane punkty x:")
        print("  " + ", ".join(f"{x:g}" for x in x_values))
        answer = input("Uzyc tych punktow i narysowac wykres? [T/n]: ").strip().casefold()
        if answer in {"", "t", "tak", "y", "yes"}:
            return x_values
        if answer in {"n", "nie", "no"}:
            print("W porządku — wpisz punkty ponownie.")
            continue
        print("Nie rozpoznaję odpowiedzi. Spróbuj jeszcze raz.")
        while True:
            answer = input("Kontynuowac z wpisanymi punktami? [T/n]: ").strip().casefold()
            if answer in {"", "t", "tak", "y", "yes"}:
                return x_values
            if answer in {"n", "nie", "no"}:
                break
            print("Wpisz T (tak) albo N (nie).")


def main() -> int:
    """Punkt wejscia programu."""
    args = build_parser().parse_args()
    try:
        run(args)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Błąd: {error}", file=sys.stderr)
        return 1
    except EOFError:
        print("Błąd: zakończono wejście przed wpisaniem punktów.", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nPrzerwano. Nic więcej nie zostało zapisane.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
