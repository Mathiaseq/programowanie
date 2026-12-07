"""Interaktywny wybor argumentow x myszka w oknie tkinter."""

import math
import tkinter as tk
from tkinter import messagebox, ttk

from cosinus import CosinusFunction


class MousePointPicker:
    """Pozwala klikac argumenty x na wykresie i pokazuje odpowiadajace im y."""

    WIDTH = 960
    HEIGHT = 540
    LEFT = 82
    RIGHT = 878
    TOP = 76
    BOTTOM = 456

    def __init__(
        self, function: CosinusFunction, x_min: float, x_max: float
    ) -> None:
        self.function = function
        self.x_min = x_min
        self.x_max = x_max
        self.x_values: list[float] = []
        self.result: list[float] | None = None

        self.root = tk.Tk()
        self.root.title("Cosinus Studio - wybierz punkty")
        self.root.configure(bg="#10152b")
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self.cancel)
        self.root.bind("<Escape>", lambda _event: self.cancel())
        self.root.bind("<BackSpace>", lambda _event: self.undo())
        self.root.bind("<Return>", lambda _event: self.finish())

        title = tk.Label(
            self.root,
            text="WYKRES COSINUS",
            font=("Segoe UI", 26, "bold"),
            fg="#ffe082",
            bg="#10152b",
            pady=6,
        )
        title.pack()
        subtitle = tk.Label(
            self.root,
            text="Kliknij wykres, aby dodac punkt. My obliczymy y za Ciebie!",
            font=("Segoe UI", 11),
            fg="#c7d2fe",
            bg="#10152b",
            pady=2,
        )
        subtitle.pack()

        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH,
            height=self.HEIGHT,
            bg="#151d38",
            highlightthickness=0,
            cursor="crosshair",
        )
        self.canvas.pack(padx=18, pady=(8, 4))
        self.canvas.bind("<Button-1>", self.add_point)
        self.draw_chart()

        self.status = tk.StringVar(
            value="Kliknij w obszar wykresu. Punkty mozesz dodawac w dowolnej kolejnosci."
        )
        tk.Label(
            self.root,
            textvariable=self.status,
            font=("Segoe UI", 10),
            fg="#e2e8f0",
            bg="#10152b",
            pady=8,
        ).pack()

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(
            "Cool.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(13, 8),
            background="#26345c",
            foreground="#f8fafc",
            borderwidth=0,
        )
        style.map(
            "Cool.TButton",
            background=[("active", "#3b4d7a"), ("disabled", "#202944")],
        )
        buttons = tk.Frame(self.root, bg="#10152b")
        buttons.pack(pady=(2, 14))
        ttk.Button(
            buttons, text="Cofnij punkt", style="Cool.TButton", command=self.undo
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            buttons, text="Wyczysc", style="Cool.TButton", command=self.clear
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            buttons,
            text="Gotowe - zapisz wykres",
            style="Cool.TButton",
            command=self.finish,
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            buttons, text="Anuluj", style="Cool.TButton", command=self.cancel
        ).pack(side=tk.LEFT, padx=5)

    def pick_points(self) -> list[float] | None:
        """Otwiera okno wyboru i zwraca argumenty albo None po anulowaniu."""
        self.root.mainloop()
        return self.result

    def draw_chart(self) -> None:
        """Rysuje siatke, cosinus i dekoracyjne fajerwerki."""
        self.canvas.delete("all")
        self._draw_firework(28, 31, "#ff6b8a")
        self._draw_firework(self.WIDTH - 28, 31, "#7c83ff")
        self.canvas.create_text(
            self.WIDTH / 2,
            25,
            text="✦   COSINUS STUDIO   ✦",
            fill="#f8fafc",
            font=("Segoe UI", 12, "bold"),
        )

        for index in range(9):
            fraction = index / 8
            x = self.LEFT + fraction * (self.RIGHT - self.LEFT)
            value = self.x_min + fraction * (self.x_max - self.x_min)
            self.canvas.create_line(
                x, self.TOP, x, self.BOTTOM, fill="#293451", dash=(3, 5)
            )
            self.canvas.create_text(
                x,
                self.BOTTOM + 19,
                text=f"{value:.2g}",
                fill="#aab6d3",
                font=("Segoe UI", 9),
            )

        y_radius = max(abs(self.function.a), 1.0) * 1.35
        self.y_min = self.function.d - y_radius
        self.y_max = self.function.d + y_radius
        for index in range(7):
            fraction = index / 6
            y = self.TOP + fraction * (self.BOTTOM - self.TOP)
            value = self.y_max - fraction * (self.y_max - self.y_min)
            self.canvas.create_line(
                self.LEFT, y, self.RIGHT, y, fill="#293451", dash=(3, 5)
            )
            self.canvas.create_text(
                self.LEFT - 32,
                y,
                text=f"{value:.2g}",
                fill="#aab6d3",
                font=("Segoe UI", 9),
            )

        self.canvas.create_rectangle(
            self.LEFT,
            self.TOP,
            self.RIGHT,
            self.BOTTOM,
            outline="#596987",
            width=1,
        )
        zero_y = self._y_to_canvas(0)
        if self.TOP <= zero_y <= self.BOTTOM:
            self.canvas.create_line(
                self.LEFT, zero_y, self.RIGHT, zero_y, fill="#8290ad", width=2
            )
        if self.x_min <= 0 <= self.x_max:
            zero_x = self._x_to_canvas(0)
            self.canvas.create_line(
                zero_x, self.TOP, zero_x, self.BOTTOM, fill="#8290ad", width=2
            )

        curve_points: list[float] = []
        for index in range(801):
            x = self.x_min + (self.x_max - self.x_min) * index / 800
            curve_points.extend(
                (self._x_to_canvas(x), self._y_to_canvas(self.function.calculate(x)))
            )
        self.canvas.create_line(
            *curve_points,
            fill="#ffb547",
            width=3,
            smooth=True,
        )
        self.canvas.create_text(
            (self.LEFT + self.RIGHT) / 2,
            self.HEIGHT - 18,
            text="x (radiany) - kliknij w poziomym miejscu, ktore wybierasz",
            fill="#b9c5df",
            font=("Segoe UI", 9),
        )
        self._draw_selected_points()

    def add_point(self, event: tk.Event) -> None:
        """Dodaje x wskazane myszka i od razu oblicza odpowiadajace y."""
        if not (self.LEFT <= event.x <= self.RIGHT and self.TOP <= event.y <= self.BOTTOM):
            return
        x = self.x_min + (event.x - self.LEFT) / (self.RIGHT - self.LEFT) * (
            self.x_max - self.x_min
        )
        if any(math.isclose(x, previous, rel_tol=0, abs_tol=1e-9) for previous in self.x_values):
            self.status.set("Ten punkt juz jest na wykresie. Kliknij w inne miejsce.")
            return
        self.x_values.append(x)
        self._draw_selected_points()
        self.status.set(
            f"Dodano x = {x:.3f}, y = {self.function.calculate(x):.3f}  "
            f"|  punktow: {len(self.x_values)}"
        )

    def _draw_selected_points(self) -> None:
        """Rysuje markery dla wszystkich wybranych punktow."""
        self.canvas.delete("selected-point")
        for x in self.x_values:
            y = self.function.calculate(x)
            px = self._x_to_canvas(x)
            py = self._y_to_canvas(y)
            self.canvas.create_oval(
                px - 8,
                py - 8,
                px + 8,
                py + 8,
                fill="#55e6c1",
                outline="#ffffff",
                width=2,
                tags="selected-point",
            )
            self.canvas.create_oval(
                px - 2,
                py - 2,
                px + 2,
                py + 2,
                fill="#10152b",
                outline="",
                tags="selected-point",
            )

    def undo(self) -> None:
        """Usuwa ostatnio dodany punkt."""
        if not self.x_values:
            self.status.set("Nie ma punktu do cofniecia.")
            return
        removed = self.x_values.pop()
        self._draw_selected_points()
        self.status.set(f"Usunieto punkt x = {removed:.3f}.")

    def clear(self) -> None:
        """Usuwa wszystkie wybrane punkty."""
        self.x_values.clear()
        self._draw_selected_points()
        self.status.set("Wyczyszczono punkty. Kliknij wykres, aby dodac nowe.")

    def finish(self) -> None:
        """Zatwierdza punkty i zamyka okno."""
        if len(self.x_values) < 2:
            self.status.set("Dodaj co najmniej 2 punkty, zanim zakonczysz.")
            return
        self.result = sorted(self.x_values)
        self.root.destroy()

    def cancel(self) -> None:
        """Anuluje wybor punktow bez zapisywania."""
        self.result = None
        self.root.destroy()

    def _x_to_canvas(self, x: float) -> float:
        return self.LEFT + (x - self.x_min) / (self.x_max - self.x_min) * (
            self.RIGHT - self.LEFT
        )

    def _y_to_canvas(self, y: float) -> float:
        return self.TOP + (self.y_max - y) / (self.y_max - self.y_min) * (
            self.BOTTOM - self.TOP
        )

    def _draw_firework(self, center_x: int, center_y: int, color: str) -> None:
        """Dodaje niewielki, statyczny fajerwerk jako ozdobe naglowka."""
        for index in range(12):
            angle = 2 * math.pi * index / 12
            inner = 5
            outer = 13 if index % 2 == 0 else 9
            self.canvas.create_line(
                center_x + math.cos(angle) * inner,
                center_y + math.sin(angle) * inner,
                center_x + math.cos(angle) * outer,
                center_y + math.sin(angle) * outer,
                fill=color,
                width=2,
            )
        self.canvas.create_oval(
            center_x - 2, center_y - 2, center_x + 2, center_y + 2,
            fill="#ffe082", outline=""
        )
