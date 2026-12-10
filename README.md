# Algorytm mrówkowy w problemie plecakowym

Projekt z Optymalizacji Globalnej (laboratorium, UWB): zastosowanie algorytmu mrówkowego (ACO)
do dyskretnego problemu plecakowego 0/1 oraz badanie wpływu jego parametrów.

## Uruchomienie

```
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
pip install -e .                 # instaluje pakiet aco_plecak z src/
python -m pytest                 # testy
python scripts/run_study.py      # badania (gdy będą gotowe)
```

## Struktura

```
aco-plecak/
├── src/aco_plecak/
│   ├── core.py          wspólny interfejs: KnapsackInstance, SolverResult
│   ├── problem/         wczytywanie, generator instancji, ocena rozwiązań
│   ├── aco/             parametry, heurystyka, budowa rozwiązań, feromon, solver
│   └── experiments/     wielokrotne uruchomienia, definicje badań, raportowanie
├── data/                instancje testowe
├── scripts/             skrypty uruchamiające badania
├── tests/               testy
├── results/             wyniki badań (poza gitem)
└── docs/                dokumentacja projektu
```

## Dokumentacja

- [docs/kontekst.md](docs/kontekst.md): temat i podstawy teoretyczne
- [docs/architektura.md](docs/architektura.md): opis modułów i plików
- [docs/interfejs.md](docs/interfejs.md): wspólne struktury danych
- [docs/konwencje.md](docs/konwencje.md): konwencje kodu, języka i gita
- [docs/decyzje.md](docs/decyzje.md): dziennik decyzji
- [docs/plan-badan.md](docs/plan-badan.md): plan badań
- [docs/status.md](docs/status.md): stan prac
- [docs/sprawozdanie/](docs/sprawozdanie/): szkic sprawozdania
