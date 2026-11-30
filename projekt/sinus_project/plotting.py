"""Rysowanie wykresu funkcji sinus i eksport do PDF."""

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from data_file import PlotData


class SinusPlotter:
    """Tworzy wykres z punktow CSV i krzywej funkcji."""

    def save_pdf(self, data: PlotData, output_path: Path) -> None:
        """Zapisuje wykres punktow oraz funkcji do pliku PDF."""
        x_values = [point[0] for point in data.points]
        y_values = [point[1] for point in data.points]
        x_min, x_max = x_values[0], x_values[-1]
        sample_count = max(500, len(data.points))
        curve_x = [
            x_min + (x_max - x_min) * index / (sample_count - 1)
            for index in range(sample_count)
        ]
        curve_y = [data.function.calculate(x) for x in curve_x]

        output_path.parent.mkdir(parents=True, exist_ok=True)
        figure, axis = plt.subplots(figsize=(9, 5.5))
        try:
            axis.scatter(x_values, y_values, s=12, label="Punkty z pliku CSV")
            axis.plot(curve_x, curve_y, color="darkorange", label=data.function.formula)
            axis.set_title("Wykres funkcji sinus")
            axis.set_xlabel("x [radiany]")
            axis.set_ylabel("y")
            axis.grid(True, linestyle="--", alpha=0.5)
            axis.legend()
            figure.tight_layout()
            figure.savefig(output_path, format="pdf")
        finally:
            plt.close(figure)
