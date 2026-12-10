# Interfejs (wspólne struktury danych)

Struktury z `src/aco_plecak/core.py`, od których zależą wszystkie moduły.
Zmiana tego kontraktu wymaga zgody obu osób.

## Ustalenia

1. Instancja problemu: nazwa, wartości, wagi, pojemność, opcjonalnie znane optimum. Instancja jest niezmienna.
2. Rozwiązanie to lista indeksów wybranych przedmiotów, np. `(0, 3, 5)`.
3. W interfejsie zwykłe typy Pythona (krotki); wewnątrz `aco/` można używać NumPy.
4. Solver zwraca: najlepszą wartość, najlepsze rozwiązanie, historię najlepszej wartości
   w kolejnych iteracjach oraz średnią / min / max wartości plecaków mrówek w każdej iteracji.
5. Wywołanie solvera: instancja, parametry (z `aco/params.py`), ziarno losowania (liczba całkowita).
   Solver tworzy własny generator losowy z ziarna i nie używa globalnego `random`.
6. Solver zawsze zwraca rozwiązanie mieszczące się w plecaku; sprawdza to `problem/evaluation.py`.

## KnapsackInstance

| Pole | Typ | Opis |
| --- | --- | --- |
| name | str | nazwa instancji |
| values | tuple[int, ...] | wartości przedmiotów p_i |
| weights | tuple[int, ...] | wagi przedmiotów w_i (dodatnie) |
| capacity | int | pojemność plecaka C |
| optimum | int lub None | znane optimum, jeśli jest |

## IterationStats (jedna iteracja algorytmu)

| Pole | Typ | Opis |
| --- | --- | --- |
| best_so_far | int | najlepsza wartość znaleziona do tej iteracji włącznie |
| colony_mean | float | średnia wartość plecaków mrówek w tej iteracji |
| colony_min | int | najgorszy plecak w tej iteracji |
| colony_max | int | najlepszy plecak w tej iteracji |

## SolverResult

| Pole | Typ | Opis |
| --- | --- | --- |
| best_value | int | najlepsza znaleziona wartość |
| best_items | tuple[int, ...] | indeksy przedmiotów najlepszego rozwiązania |
| history | tuple[IterationStats, ...] | statystyki każdej iteracji, po kolei |

## Funkcja solvera (w `aco/solver.py`)

| Element | Opis |
| --- | --- |
| wejście | `KnapsackInstance`, parametry ACO, ziarno (int) |
| wyjście | `SolverResult` |
| gwarancje | wynik zawsze dopuszczalny; to samo ziarno daje ten sam wynik |
