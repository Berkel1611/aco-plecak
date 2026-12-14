# Konwencje

## Język

| Gdzie | Język |
| --- | --- |
| Komunikaty commitów | angielski |
| Nazwy w kodzie (zmienne, funkcje, klasy, pliki) | angielski |
| Komentarze i docstringi | polski lub angielski |
| Dokumentacja w `docs/` | polski |

## Kod

- Python 3.10+, układ `src/` (pakiet `aco_plecak`).
- Uruchamianie z katalogu głównego po `pip install -e .`.
- Testy: `pytest`, pliki `tests/test_*.py`.
- Losowość zawsze przez przekazywane ziarno (`seed`), nigdy przez globalny `random`.

## Git

- Komunikaty commitów po angielsku.
- Nie commitujemy bezpośrednio do `main`; każda praca na osobnej gałęzi.
- Nazwy gałęzi: `typ/krotki-opis` po angielsku, np. `feat/problem-evaluation`, `fix/...`, `docs/...`.
