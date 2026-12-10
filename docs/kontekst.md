# Kontekst projektu

Pełny research: [Algorytm mrówkowy (ACO) w problemie plecakowym – research](https://claude.ai/artifact/LTqywEUSL3eNYNcGANd3xD)

## Problem plecakowy 0/1

n przedmiotów, przedmiot i ma wartość p_i i wagę w_i, plecak ma pojemność C.
Wybieramy x_i ∈ {0, 1}, maksymalizując Σ p_i·x_i przy Σ w_i·x_i ≤ C.

- Problem NP-trudny; przegląd wszystkich 2^n podzbiorów jest niewykonalny dla dużych n.
- Programowanie dynamiczne daje optimum w czasie O(n·C) (pseudowielomianowo).
- Algorytm zachłanny wg p/w jest szybki, ale nie gwarantuje optimum.

## Algorytm mrówkowy (ACO)

- Mrówki budują rozwiązania krok po kroku, losując kolejne przedmioty ruletką
  z wagą τ_i^α · η_i^β.
- τ: feromon (pamięć kolonii), η: heurystyka (np. p_i / w_i).
- Po iteracji: parowanie τ ← (1 − ρ)·τ, potem depozyt na przedmiotach z dobrych rozwiązań.
- Warianty: AS (depozyt wszystkich mrówek), MMAS (tylko najlepsza, τ ∈ [τmin, τmax]),
  ACS (reguła q0, lokalna aktualizacja feromonu).

## Dopasowanie ACO do plecaka

- Feromon leży na przedmiotach (Leguizamón i Michalewicz 1999), nie na krawędziach jak w TSP.
- Mrówka wybiera tylko spośród przedmiotów, które się mieszczą, więc każde rozwiązanie
  jest dopuszczalne.

## Najważniejsze źródła

1. Leguizamón, Michalewicz (1999), A new version of Ant System for subset problems, CEC'99
2. Dorigo, Stützle (2018), Ant Colony Optimization: Overview and Recent Advances
3. Fidanova (2007), Ant Colony Optimization and Multiple Knapsack Problem
4. Pisinger (2005), Where are the hard knapsack problems?
