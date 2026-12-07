"""Interaktywny wybor argumentow x myszka w oknie tkinter."""

import math
import tkinter as tk
from tkinter import ttk

from cosinus import CosinusFunction


class MousePointPicker:
    """Pozwala klikac argumenty x na wykresie i pokazuje odpowiadajace im y."""

    WIDTH = 960
    HEIGHT = 500
    LEFT = 82
    RIGHT = 878
    TOP = 76
    BOTTOM = 420

    def __init__(
        self, function: CosinusFunction, x_min: float, x_max: float
    ) -> None:
        self.function = function
        self.x_min = x_min
        self.x_max = x_max
        self.x_values: list[float] = []
        self.result: list[float] | None = None
        self.closing = False
        self.firework_number = 0

        self.root = tk.Tk()
        self.root.title("Cosinus Lab | Interaktywny wykres")
        self.root.configure(bg="#090d1c")
        self.root.resizable(False, False)
        self._center_window()
        self.root.protocol("WM_DELETE_WINDOW", self.cancel)
        self.root.bind("<Escape>", lambda _event: self.cancel())
        self.root.bind("<BackSpace>", lambda _event: self.undo())
        self.root.bind("<Return>", lambda _event: self.finish())

        title = tk.Label(
            self.root,
            text="COSINUS LAB",
            font=("Segoe UI", 28, "bold"),
            fg="#f8fafc",
            bg="#090d1c",
        )
        title.pack(pady=(12, 0))
        subtitle = tk.Label(
            self.root,
            text="INTERAKTYWNE STUDIO MATEMATYCZNE  /  kliknij x, a obliczymy y",
            font=("Segoe UI", 10, "bold"),
            fg="#91a4c7",
            bg="#090d1c",
        )
        subtitle.pack(pady=(0, 7))

        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH,
            height=self.HEIGHT,
            bg="#101831",
            highlightthickness=0,
            cursor="crosshair",
        )
        self.canvas.pack(padx=18, pady=(4, 2))
        self.canvas.bind("<Button-1>", self.add_point)
        self.canvas.bind("<Motion>", self.preview_point)
        self.canvas.bind("<Leave>", self.clear_preview)
        self.draw_chart()

        self.status = tk.StringVar(
            value="Gotowy na punkty? Kliknij w obszar wykresu, aby zaczac."
        )
        tk.Label(
            self.root,
            textvariable=self.status,
            font=("Segoe UI", 10, "bold"),
            fg="#dce7ff",
            bg="#090d1c",
            pady=7,
        ).pack()

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(
            "Cool.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(14, 9),
            background="#1c2a49",
            foreground="#f8fafc",
            borderwidth=0,
        )
        style.map(
            "Cool.TButton",
            background=[("active", "#334a75"), ("disabled", "#202944")],
        )
        buttons = tk.Frame(self.root, bg="#090d1c")
        buttons.pack(pady=(2, 5))
        ttk.Button(
            buttons, text="Cofnij punkt", style="Cool.TButton", command=self.undo
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            buttons, text="Wyczysc", style="Cool.TButton", command=self.clear
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            buttons,
            text="Gotowe  /  zapisz",
            style="Cool.TButton",
            command=self.finish,
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            buttons, text="Anuluj", style="Cool.TButton", command=self.cancel
        ).pack(side=tk.LEFT, padx=5)
        tk.Label(
            self.root,
            text="BACKSPACE: cofnij    ENTER: gotowe    ESC: anuluj"
            "       |       Punkty mozesz klikac w dowolnej kolejnosci",
            font=("Segoe UI", 8),
            fg="#7183a6",
            bg="#090d1c",
        ).pack(pady=(0, 10))

    def _center_window(self) -> None:
        """Ustawia okno na srodku ekranu."""
        self.root.update_idletasks()
        width = self.WIDTH + 36
        height = 690
        left = max(0, (self.root.winfo_screenwidth() - width) // 2)
        top = max(0, (self.root.winfo_screenheight() - height) // 2)
        self.root.geometry(f"{width}x{height}+{left}+{top}")

    def pick_points(self) -> list[float] | None:
        """Otwiera okno wyboru i zwraca argumenty albo None po anulowaniu."""
        self.root.mainloop()
        return self.result

    def draw_chart(self) -> None:
        """Rysuje siatke, cosinus i dekoracyjne fajerwerki."""
        self.canvas.delete("all")
        self.canvas.create_rectangle(
            1, 1, self.WIDTH - 1, self.HEIGHT - 1,
            outline="#263455", width=2
        )
        self._draw_firework(28, 31, "#ff6b8a")
        self._draw_firework(self.WIDTH - 28, 31, "#7c83ff")
        self.canvas.create_text(
            self.WIDTH / 2,
            25,
            text="✦   COSINUS STUDIO   ✦",
            fill="#cbd8f5",
            font=("Segoe UI", 12, "bold"),
        )

        for index in range(9):
            fraction = index / 8
            x = self.LEFT + fraction * (self.RIGHT - self.LEFT)
            value = self.x_min + fraction * (self.x_max - self.x_min)
            self.canvas.create_line(
                x, self.TOP, x, self.BOTTOM, fill="#26324d", dash=(2, 5)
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
                self.LEFT, y, self.RIGHT, y, fill="#26324d", dash=(2, 5)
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
            outline="#536687",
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
            fill="#ff8d3a",
            width=10,
            smooth=True,
            stipple="gray50",
            tags="cosine-glow",
        )
        self.canvas.create_line(
            *curve_points,
            fill="#ffbd59",
            width=4,
            smooth=True,
            tags="cosine-line",
        )
        self.canvas.create_text(
            (self.LEFT + self.RIGHT) / 2,
            self.HEIGHT - 18,
            text="ARGUMENT x (RAD)   |   kliknij, aby umiescic punkt na krzywej",
            fill="#b9c5df",
            font=("Segoe UI", 9, "bold"),
        )
        self._draw_selected_points()

    def add_point(self, event: tk.Event) -> None:
        """Dodaje x wskazane myszka i od razu oblicza odpowiadajace y."""
        if not (self.LEFT <= event.x <= self.RIGHT and self.TOP <= event.y <= self.BOTTOM):
            return
        x = self.x_min + (event.x - self.LEFT) / (self.RIGHT - self.LEFT) * (
            self.x_max - self.x_min
        )
        click_tolerance = (self.x_max - self.x_min) / (self.RIGHT - self.LEFT) * 0.7
        if any(abs(x - previous) < click_tolerance for previous in self.x_values):
            self.status.set("Punkt jest juz wybrany obok tego miejsca. Sprobuj troche dalej.")
            return
        self.x_values.append(x)
        self._draw_selected_points()
        self.status.set(
            f"✦  Punkt {len(self.x_values)} dodany  |  "
            f"x = {x:.3f}     y = {self.function.calculate(x):.3f}"
        )
        self._launch_firework(event.x, self._y_to_canvas(self.function.calculate(x)))

    def preview_point(self, event: tk.Event) -> None:
        """Pokazuje podglad wspolrzednych pod kursorem, przyciagniety do krzywej."""
        if not (self.LEFT <= event.x <= self.RIGHT and self.TOP <= event.y <= self.BOTTOM):
            self.clear_preview()
            return
        x = self.x_min + (event.x - self.LEFT) / (self.RIGHT - self.LEFT) * (
            self.x_max - self.x_min
        )
        y = self.function.calculate(x)
        px, py = self._x_to_canvas(x), self._y_to_canvas(y)
        self.canvas.delete("cursor-preview")
        self.canvas.create_line(
            px, self.TOP, px, self.BOTTOM,
            fill="#8da2c8", dash=(3, 4), tags="cursor-preview"
        )
        self.canvas.create_oval(
            px - 6, py - 6, px + 6, py + 6,
            fill="#ffffff", outline="#ffbd59", width=2,
            tags="cursor-preview"
        )
        self.status.set(
            f"Podglad  |  x = {x:.3f}     y = {y:.3f}  |  "
            f"wybrane punkty: {len(self.x_values)}"
        )

    def clear_preview(self, _event: tk.Event | None = None) -> None:
        """Usuwa podglad kursora z wykresu."""
        self.canvas.delete("cursor-preview")

    def _draw_selected_points(self) -> None:
        """Rysuje markery dla wszystkich wybranych punktow."""
        self.canvas.delete("selected-point")
        for x in self.x_values:
            point_number = self.x_values.index(x) + 1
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
            self.canvas.create_text(
                px,
                py - 17,
                text=str(point_number),
                fill="#d9fff3",
                font=("Segoe UI", 9, "bold"),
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
        if self.closing:
            return
        if len(self.x_values) < 2:
            self.status.set("Dodaj co najmniej 2 punkty, zanim zakonczysz.")
            return
        self.result = sorted(self.x_values)
        self.closing = True
        self.status.set("Punkty gotowe! Odpalamy konfetti i zapisujemy wykres...")
        self._launch_firework(self.WIDTH // 2, self.HEIGHT // 2, "#55e6c1")
        self.root.after(500, self.root.destroy)

    def cancel(self) -> None:
        """Anuluje wybor punktow bez zapisywania."""
        if self.closing:
            return
        self.closing = True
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

    def _launch_firework(
        self, center_x: float, center_y: float, color: str | None = None
    ) -> None:
        """Odtwarza mala animacje fajerwerku jako nagrode za klikniecie."""
        palette = ("#ff6b8a", "#7c83ff", "#55e6c1", "#ffe082", "#ff9f43")
        if color is None:
            color = palette[self.firework_number % len(palette)]
        self.firework_number += 1
        tag = f"firework-{self.firework_number}"
        self._animate_firework(center_x, center_y, color, tag, frame=0)

    def _animate_firework(
        self, center_x: float, center_y: float, color: str, tag: str, frame: int
    ) -> None:
        """Rysuje kolejne klatki rozbłysku i sam sprzata elementy animacji."""
        if frame >= 5:
            self.canvas.delete(tag)
            return
        self.canvas.delete(tag)
        radius = 5 + frame * 6
        for index in range(10):
            angle = 2 * math.pi * index / 10
            inner = max(1, radius - 5)
            self.canvas.create_line(
                center_x + math.cos(angle) * inner,
                center_y + math.sin(angle) * inner,
                center_x + math.cos(angle) * radius,
                center_y + math.sin(angle) * radius,
                fill=color,
                width=max(1, 3 - frame // 2),
                tags=tag,
            )
        self.root.after(
            55,
            lambda: self._animate_firework(
                center_x, center_y, color, tag, frame + 1
            ),
        )
