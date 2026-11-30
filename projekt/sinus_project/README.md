# Wykres funkcji sinus

Program realizuje punkt 5 zadania: generuje punkty funkcji sinus do pliku CSV,
odczytuje je, rysuje wykres i zapisuje go jako PDF.

## Uruchomienie

Wymagany jest Python 3.10 lub nowszy oraz biblioteka Matplotlib.

```text
python -m pip install -r requirements.txt
python main.py
```

Domyslnie w biezacym katalogu powstana:

- `punkty_sinusa.csv` — wspolczynniki funkcji i lista punktow `x,y`,
- `wykres_sinusa.pdf` — wykres punktow z CSV oraz krzywa funkcji.

Przykladowe ustawienia:

```text
python main.py --a 2 --b 0.5 --c 1 --d -1 --start -6.28 --end 6.28 --points 300
python main.py --data dane\sinus.csv --pdf wykres\sinus.pdf
```

Program sprawdza przedzial i liczbe punktow. Przy odczycie CSV wykrywa m.in.
brak pliku, brak wymaganych metadanych, niepoprawny naglowek, nieliczbowe lub
nieskonczone wartosci oraz nieuporzadkowane wspolrzedne `x`.
Sprawdza takze, czy zapisane wartosci `y` odpowiadaja wzorowi i wspolczynnikom
z naglowka pliku.

## Budowa i OOP

- `sinus.py` zawiera abstrakcyjna klase bazowa `MathFunction` i dziedziczaca
  po niej klase `SinusFunction`. Wspolczynniki opisuja wzor
  `y = a * sin(b*x + c) + d`.
- `data_file.py` zawiera `CsvDataRepository`, odpowiedzialne za generowanie,
  zapis i walidacje danych oraz klase `PlotData`.
- `plotting.py` zawiera `SinusPlotter`, ktory rysuje dane odczytane z CSV
  i wyliczona krzywa, a nastepnie eksportuje wykres do PDF.
- `main.py` laczy te elementy i obsluguje argumenty uruchomieniowe oraz bledy.

Sinus korzysta z radianow (tak jak funkcje trygonometryczne w Pythonie).
