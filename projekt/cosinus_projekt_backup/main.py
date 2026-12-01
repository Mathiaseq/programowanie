"""Program do generowania i rysowania wykresu funkcji cosinus."""

import argparse
import math
import sys
from pathlib import Path

from data_file import CsvDataRepository
from plotting import CosinusPlotter
from cosinus import CosinusFunction


def build_parser() -> argparse.ArgumentParser:
    """Tworzy parser argumentow programu."""
    parser = argparse.ArgumentParser(
        description="Generuje dane funkcji cosinus, rysuje wykres i zapisuje go do PDF."
    )
    parser.add_argument("--data", type=Path, default=Path("punkty_cosinusa.csv"),
                        help="plik CSV z punktami (domyslnie: punkty_cosinusa.csv)")
    parser.add_argument("--pdf", type=Path, default=Path("wykres_cosinusa.pdf"),
                        help="plik wyjsciowy PDF (domyslnie: wykres_cosinusa.pdf)")
    parser.add_argument("--a", type=float, default=1.0, help="amplituda funkcji")
    parser.add_argument("--b", type=float, default=1.0, help="wspolczynnik przy x")
    parser.add_argument("--c", type=float, default=0.0, help="przesuniecie fazowe")
    parser.add_argument("--d", type=float, default=0.0, help="przesuniecie pionowe")
    parser.add_argument("--start", type=float, default=-2.0 * math.pi,
                        help="poczatek przedzialu x")
    parser.add_argument("--end", type=float, default=2.0 * math.pi,
                        help="koniec przedzialu x")
    parser.add_argument("--points", type=int, default=500,
                        help="liczba generowanych punktow (co najmniej 2)")
    return parser


def run(args: argparse.Namespace) -> None:
    """Generuje plik z danymi, odczytuje go i zapisuje wykres."""
    if not math.isfinite(args.start) or not math.isfinite(args.end):
        raise ValueError("Granice przedzialu musza byc skonczonymi liczbami.")
    if args.start >= args.end:
        raise ValueError("Poczatek przedzialu musi byc mniejszy od konca.")
    if args.points < 2:
        raise ValueError("Liczba punktow musi wynosic co najmniej 2.")

    project_dir = Path(__file__).resolve().parent
    data_path = args.data if args.data.is_absolute() else project_dir / args.data
    pdf_path = args.pdf if args.pdf.is_absolute() else project_dir / args.pdf

    function = CosinusFunction(a=args.a, b=args.b, c=args.c, d=args.d)
    repository = CsvDataRepository()
    repository.save(data_path, function, args.start, args.end, args.points)

    data = repository.load(data_path)
    plotter = CosinusPlotter()
    plotter.save_pdf(data, pdf_path)

    print(f"Zapisano {len(data.points)} punktow do pliku: {data_path}")
    print(f"Zapisano wykres do pliku PDF: {pdf_path}")
    print(f"Funkcja: {data.function.formula}")


def main() -> int:
    """Punkt wejscia programu."""
    parser = build_parser()
    args = parser.parse_args()
    try:
        run(args)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Blad: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
