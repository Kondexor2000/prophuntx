# Raport QA — Prop Hunt X (`dev-branch`)

## Zakres automatyzacji

Repozytorium nie miało wcześniej testów ani workflow CI. Dodano trzy warstwy kontroli uruchamiane w GitHub Actions. Testy integralności uwzględniają też konfiguracje serwera, szablony Lua oraz manifest aktualizacji, które są obecne na `master`:

1. **Integralność repozytorium** — sprawdza wymagane pliki startowe gamemodu i Fretty, zgodność metadanych, obecność oczekiwanych grup kodu i zasobów oraz rozwiązywanie tekstur wskazanych w plikach VMT.
2. **Składnia GLua** — GLuaFixer lintuje kod Lua/GLua projektu.
3. **E2E serwera** — pobiera dedykowany serwer Garry’s Mod przez SteamCMD, instaluje `prop_hunt` wraz z zależnym `fretta`, uruchamia mapę `gm_construct` i wykonuje sondę wewnątrz serwera. Test potwierdza wybór gamemodu i inicjalizację przestrzeni `PHX` oraz `GAMEMODE`, a także wykrywa komunikaty o błędach ładowania Lua.

Workflow znajduje się w `.github/workflows/qa.yml`; testy strukturalne w `tests/test_project_qa.py`; sonda serwerowa w `tests/gmod/autorun/server/prophuntx_qa.lua`.

## Uruchamianie lokalne

Testy integralności:

```sh
python -m unittest discover -s tests -p 'test_*.py' -v
```

Test serwera E2E uruchamia się w GitHub Actions. Wymaga pobrania i uruchomienia dedykowanego serwera Garry’s Mod przez SteamCMD.

## Ograniczenia pokrycia

Test E2E sprawdza start i inicjalizację serwera, nie pełną rundę z graczami. Nie weryfikuje interfejsu klienta, sterowania, synchronizacji sieciowej w sesji wieloosobowej ani wszystkich kombinacji map i konfiguracji. Pełne pokrycie zachowań wymaga klienta gry oraz scenariuszy z co najmniej dwoma graczami. Testy strukturalne i lint również nie dowodzą poprawności logiki w każdej sytuacji; stanowią automatyczną kontrolę regresji dla najważniejszych warstw projektu.

## Status wykonania

Dodano definicje testów i CI. W tej sesji nie uruchamiano testów; ich wynik pojawi się po uruchomieniu workflow na GitHub Actions lub po lokalnym wywołaniu polecenia powyżej.

## Wynik testów lokalnych — 30.11.2026

Użytkownik uruchomił testy integralności projektu poleceniem:

```text
python -m unittest discover -s tests -p 'test_*.py' -v
```

**Wynik na `dev-branch`: 5 testów zaliczonych, 0 błędów, czas 0,464 s.** Potwierdzono poprawność metadanych gamemodu, ścieżek tekstur VMT, obecność oczekiwanych grup kodu i zasobów, wymaganych plików startowych oraz plików smoke testu serwerowego.

Na `master` test integralności został rozszerzony o wszystkie pliki Lua w repozytorium, konfiguracje serwera, szablony Lua i pola manifestu aktualizacji. Wynik testów tej rozszerzonej wersji wymaga uruchomienia jej na `master`.
