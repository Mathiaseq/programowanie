"""Rysowanie wykresu funkcji cosinus i eksport do PDF."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from data_file import PlotData


class CosinusPlotter:
    """Tworzy estetyczny wykres z punktow CSV i krzywej funkcji."""

    def save_pdf(self, data: PlotData, output_path: Path) -> None:
        """Zapisuje punkty, krzywa i osie ukladu wspolrzednych do PDF."""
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
        figure, axis = plt.subplots(figsize=(9, 5.5), facecolor="#f4f7fb")
        try:
            axis.set_facecolor("#ffffff")
            axis.scatter(
                x_values,
                y_values,
                s=18,
                color="#168aad",
                edgecolors="white",
                linewidths=0.4,
                label="Punkty z pliku CSV",
                zorder=3,
            )
            axis.plot(
                curve_x,
                curve_y,
                color="#f26419",
                linewidth=2.5,
                label=data.function.formula,
                zorder=2,
            )
            axis.axhline(0, color="#263238", linewidth=1.2, zorder=1)
            if x_min <= 0 <= x_max:
                axis.axvline(0, color="#263238", linewidth=1.2, zorder=1)
            axis.set_title("Wykres funkcji cosinus")
            axis.set_xlabel("x [radiany]")
            axis.set_ylabel("y")
            axis.grid(True, linestyle="--", linewidth=0.7, color="#cbd5e1", alpha=0.8)
            axis.legend(frameon=True, facecolor="white", framealpha=0.95)
            axis.margins(x=0.02, y=0.12)
            figure.tight_layout()
            figure.savefig(output_path, format="pdf")
        finally:
            plt.close(figure)
