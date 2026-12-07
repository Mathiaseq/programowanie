# Projekt funkcji cosinus

Program domyślnie otwiera okno graficzne, w którym punkty wybiera się
kliknięciem myszą. Pokazuje efektowny wykres cosinusa, oblicza `y` dla
klikniętych argumentów `x`, a następnie zapisuje dane do CSV i wykres do PDF.
Można też użyć trybu konsolowego.

## Uruchomienie

Wymagany jest Python 3.10 lub nowszy oraz biblioteka Matplotlib.

```text
python -m pip install -r requirements.txt
python main.py
```

Kliknij co najmniej dwa różne miejsca w obszarze wykresu, aby dodać punkty.
Wartości `x` są w radianach; `y` program oblicza automatycznie. Kolejność
kliknięć jest dowolna. Przyciski pozwalają cofnąć ostatni punkt, wyczyścić
wybór, zapisać wykres albo anulować. Skróty klawiaturowe: Backspace cofa,
Enter zatwierdza, Escape anuluje. Najedź kursorem na obszar wykresu, aby
zobaczyć podgląd współrzędnych i pionową linię pomocniczą. Kliknięcia pokazują
numer punktu i animowany fajerwerk. Zapisany PDF ma duży nagłówek, poświatę
na krzywej, wyróżnione punkty oraz podsumowanie wzoru i liczby punktów.
Zakres osi x można zmienić, np.:

```text
python main.py --start -3.14 --end 3.14
```

W razie potrzeby można wybrać punkty jak wcześniej, wpisując argumenty
w konsoli:

```text
python main.py --console
```

Domyślnie w folderze projektu powstaną:

- `punkty_cosinusa.csv` — obliczone współrzędne `x,y` i opis funkcji,
- `wykres_cosinusa.pdf` — kolorowy wykres z punktami, krzywą cosinusa i osiami,
- `argumenty_cosinusa.csv` — wartości `x` wybrane myszą lub wpisane w konsoli.

Wzór to `y = a * cos(b*x + c) + d`. Współczynniki można zmienić przy
uruchomieniu, np.:

```text
python main.py --a 2 --b 0.5 --c 1 --d -1
```

Można też wskazać inne pliki wyjściowe i plik, do którego zapisane zostaną
argumenty x z konsoli:

```text
python main.py --input moje_x.csv --data moje_punkty.csv --pdf moj_wykres.pdf
```

## Budowa i programowanie obiektowe

- `cosinus.py` zawiera abstrakcyjną klasę `MathFunction` oraz dziedziczącą
  po niej klasę `CosinusFunction`.
- `data_file.py` zawiera `CsvDataRepository`, który odczytuje argumenty,
  generuje współrzędne i sprawdza poprawny format plików.
- `plotting.py` zawiera `CosinusPlotter`, rysujący wykres i zapisujący PDF.
- `main.py` łączy moduły, obsługuje argumenty i zgłasza czytelne błędy.

Niepoprawny lub brakujący plik, nieliczbowe wartości, powtórzone lub
nieuporządkowane argumenty oraz niezgodne dane są zgłaszane jako błędy.
