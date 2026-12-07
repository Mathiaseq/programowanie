# Projekt funkcji cosinus

Program prowadzi użytkownika przez wpisanie argumentów `x` w konsoli.
Pokazuje przykłady, pozwala cofnąć ostatni punkt i sprawdzić listę przed
zapisaniem. Następnie zapisuje argumenty do CSV, oblicza wartości `y`,
zapisuje punkty do osobnego CSV i tworzy wykres PDF.

## Uruchomienie

Wymagany jest Python 3.10 lub nowszy oraz biblioteka Matplotlib.

```text
python -m pip install -r requirements.txt
python main.py
```

Po uruchomieniu wpisuj argumenty x po jednym. Możesz używać kropki lub
przecinka dziesiętnego, np. `1.5` albo `1,5`. Argumenty cosinusa podaje się
w radianach. Muszą być rosnące i bez powtórzeń; wymagane są co najmniej dwa.
Pusta linia kończy wpisywanie. Wpisz `cofnij`, aby usunąć ostatni punkt,
albo `pomoc`, aby przypomnieć sobie polecenia. Przed tworzeniem wykresu
program pokazuje wpisaną listę i prosi o potwierdzenie.

Domyślnie w folderze projektu powstaną:

- `punkty_cosinusa.csv` — obliczone wspolrzedne `x,y` i opis funkcji,
- `wykres_cosinusa.pdf` — wykres z punktami, krzywa cosinusa i osiami.
- `argumenty_cosinusa.csv` — wartosci `x` podane podczas uruchomienia programu.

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
