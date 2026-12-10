# Architektura

Opis modułów i plików projektu: za co odpowiadają, czego potrzebują i co dostarczają.

## Zasady

- Wszystkie moduły zależą od `core.py`, który definiuje wspólne struktury danych.
- `aco/` nie wie nic o tym, skąd pochodzą instancje ani jak wyniki trafią do sprawozdania.
- `experiments/` korzysta z solvera tylko przez jego funkcję wejściową, nie zna jego wnętrza.
- Losowość jest zawsze sterowana ziarnem przekazywanym z zewnątrz.

## Przepływ danych

```
problem/ (instancja) ──► aco/solver ──► wynik ──► experiments/ (powtórzenia, statystyki) ──► results/
```

## `src/aco_plecak/core.py`

Wspólne struktury danych używane przez wszystkie moduły (szczegóły w `interfejs.md`):
- **instancja problemu**: wartości i wagi przedmiotów, pojemność plecaka, nazwa;
- **wynik uruchomienia**: najlepsza wartość, wybrane przedmioty, historia przebiegu.

Nie zawiera logiki algorytmu. Zmienia się rzadko, bo od niego zależy reszta.

## `src/aco_plecak/problem/`: problem plecakowy

| Plik | Opis |
| --- | --- |
| `evaluation.py` | Ocena rozwiązania: łączna wartość, łączna waga, sprawdzenie, czy mieści się w pojemności. Jedno źródło prawdy o tym, czy rozwiązanie jest poprawne. Używane w ACO i w testach. |
| `loaders.py` | Wczytywanie instancji z plików w `data/` i zamiana na strukturę z `core.py`. Format plików zależy od wybranych zbiorów. |
| `generator.py` | Tworzenie losowych instancji o zadanej liczbie przedmiotów i zakresie wag oraz wartości. Ziarno losowania zapewnia powtarzalność. |

## `src/aco_plecak/aco/`: algorytm mrówkowy

| Plik | Opis |
| --- | --- |
| `params.py` | Parametry algorytmu w jednym miejscu: liczba mrówek, liczba iteracji, α (waga feromonu), β (waga heurystyki), ρ (parowanie), początkowa wartość feromonu. |
| `heuristics.py` | Heurystyka η: atrakcyjność przedmiotu niezależna od uczenia się, w najprostszej wersji wartość / waga. |
| `construction.py` | Budowa rozwiązania przez jedną mrówkę: start od pustego plecaka, wybór przedmiotów spośród mieszczących się, z prawdopodobieństwem proporcjonalnym do τ^α · η^β, aż nic się nie zmieści. |
| `pheromone.py` | Operacje na feromonie: inicjalizacja, parowanie (τ ← (1 − ρ)·τ), depozyt na przedmiotach z rozwiązań. |
| `solver.py` | Główna pętla: w każdej iteracji wszystkie mrówki budują rozwiązania, potem aktualizacja feromonu. Zapamiętuje najlepsze rozwiązanie i historię przebiegu. Jedyny plik `aco/`, z którego korzystają inne moduły. |

## `src/aco_plecak/experiments/`: badania

| Plik | Opis |
| --- | --- |
| `runner.py` | Wielokrotne uruchomienie solvera z różnymi ziarnami i zebranie statystyk (średnia, min, max), zgodnie z wytycznymi sprawozdania. |
| `studies.py` | Definicje badań: który parametr się zmienia i w jakich wartościach. Jedno badanie odpowiada jednej tabeli w sprawozdaniu. |
| `reporting.py` | Zapis wyników do `results/` (CSV) oraz tabele i wykresy przebiegu. |

## Pozostałe foldery

| Folder | Opis |
| --- | --- |
| `scripts/` | Punkty wejścia uruchamiane z linii poleceń, np. `run_study.py` uruchamia wybrane badanie. |
| `tests/` | Testy `pytest`: `test_problem.py` (ocena rozwiązań, wczytywanie), `test_aco.py` (budowa rozwiązania, feromon, solver na małym przykładzie). |
| `data/` | Instancje testowe. |
| `results/` | Wyniki badań, generowane, poza gitem. |
| `docs/` | Dokumentacja projektu. |
