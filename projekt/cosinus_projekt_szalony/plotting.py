"""Rysowanie wykresu funkcji cosinus i eksport do PDF."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects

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
        figure, axis = plt.subplots(figsize=(10, 6), facecolor="#10152b")
        try:
            axis.set_facecolor("#f8faff")
            axis.scatter(
                x_values,
                y_values,
                s=48,
                color="#168aad",
                edgecolors="white",
                linewidths=0.8,
                label="Punkty z pliku CSV",
                zorder=3,
            )
            curve, = axis.plot(
                curve_x,
                curve_y,
                color="#f26419",
                linewidth=3,
                label=data.function.formula,
                zorder=2,
            )
            curve.set_path_effects(
                [
                    path_effects.Stroke(
                        linewidth=8, foreground="#ff8d3a", alpha=0.25
                    ),
                    path_effects.Normal(),
                ]
            )
            axis.axhline(0, color="#263238", linewidth=1.2, zorder=1)
            if x_min <= 0 <= x_max:
                axis.axvline(0, color="#263238", linewidth=1.2, zorder=1)
            figure.suptitle(
                "WYKRES COSINUS",
                fontsize=22,
                fontweight="bold",
                color="#ffe082",
                y=0.98,
            )
            figure.text(
                0.5,
                0.925,
                f"{data.function.formula}     |     liczba punktow: {len(data.points)}",
                ha="center",
                fontsize=9,
                color="#dce7ff",
            )
            axis.set_xlabel("x [radiany]")
            axis.set_ylabel("y")
            axis.grid(True, linestyle="--", linewidth=0.7, color="#cbd5e1", alpha=0.8)
            axis.legend(frameon=True, facecolor="white", framealpha=0.95)
            axis.margins(x=0.02, y=0.12)
            axis.set_position([0.11, 0.13, 0.84, 0.72])
            figure.text(0.025, 0.94, "✦", fontsize=22, color="#ff6b8a")
            figure.text(0.925, 0.94, "✦", fontsize=22, color="#7c83ff")
            figure.savefig(output_path, format="pdf")
        finally:
            plt.close(figure)
