# Projekt funkcji cosinus

Program prosi w konsoli o wpisanie argumentow `x`. Wpisz je po jednym
w wierszu i zakoncz pustym wierszem. Program zapisze argumenty do pliku CSV,
odczyta je, obliczy wartosci `y`, zapisze punkty do osobnego CSV i utworzy PDF.

## Uruchomienie

Wymagany jest Python 3.10 lub nowszy oraz biblioteka Matplotlib.

```text
python -m pip install -r requirements.txt
python main.py
```

Po uruchomieniu wpisz argumenty x, kazdy w osobnym wierszu. Gdy wpiszesz
ostatni punkt, nacisnij Enter w pustym wierszu, aby kontynuowac. Wymagane
sa co najmniej dwa argumenty, podane w kolejnosci rosnacej i bez powtorzen.
Uzywaj kropki w liczbach dziesietnych. Argumenty cosinusa podaje sie
w radianach.

Domyslnie w folderze projektu powstana:

- `punkty_cosinusa.csv` — obliczone wspolrzedne `x,y` i opis funkcji,
- `wykres_cosinusa.pdf` — wykres z punktami, krzywa cosinusa i osiami.
- `argumenty_cosinusa.csv` — wartosci `x` podane podczas uruchomienia programu.

Wzor to `y = a * cos(b*x + c) + d`. Wspolczynniki mozna zmienic przy
uruchomieniu, np.:

```text
python main.py --a 2 --b 0.5 --c 1 --d -1
```

Mozna tez wskazac inne pliki wyjsciowe i plik, do ktorego zapisane zostana
argumenty x z konsoli:

```text
python main.py --input moje_x.csv --data moje_punkty.csv --pdf moj_wykres.pdf
```

## Budowa i programowanie obiektowe

- `cosinus.py` zawiera abstrakcyjna klase `MathFunction` oraz dziedziczaca
  po niej klase `CosinusFunction`.
- `data_file.py` zawiera `CsvDataRepository`, ktory odczytuje argumenty,
  generuje wspolrzedne i sprawdza poprawny format plikow.
- `plotting.py` zawiera `CosinusPlotter`, rysujacy wykres i zapisujacy PDF.
- `main.py` laczy moduly, obsluguje argumenty i zglasza czytelne bledy.

Niepoprawny lub brakujacy plik, nieliczbowe wartosci, powtorzone lub
nieuporzadkowane argumenty oraz niezgodne dane sa zglaszane jako bledy.
