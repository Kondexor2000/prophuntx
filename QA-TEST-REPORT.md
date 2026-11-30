# Raport testów QA — Prop Hunt X

Data wykonania: 30.11.2026

## Wyniki uruchomione lokalnie

| Branch | Commit | Testy integralności | Wynik | Czas |
|---|---|---:|---|---:|
| `master` | `d974b6a` | 6 | **6 zaliczonych, 0 błędów** | 0,181 s |
| `dev-branch` | `f54a036` | 5 | **5 zaliczonych, 0 błędów** | 0,209 s |

Polecenie użyte w obu kopiach:

```sh
python -m unittest discover -s tests -p 'test_*.py' -v
```

Szósty test na `master` sprawdza konfiguracje serwera, pliki dokumentacji i manifest aktualizacji. `master` zawiera te elementy, `dev-branch` ich nie ma.

## Zakres testów integralności

- wymagane pliki wejściowe gamemodu Prop Hunt X i Fretty;
- nazwa, tytuł i identyfikator Workshop w metadanych gamemodu;
- obecność grup kodu, języków i zasobów VMT/VTF/MDL;
- niepuste pliki Lua w całym klonie (`master` obejmuje też skrypty w `templates/`);
- rozwiązywanie lokalnych odwołań do tekstur z plików VMT;
- obecność sondy serwera i workflow QA;
- na `master`: konfiguracje serwera, dokumentacja i wymagane pola `updates/update.json`.

W klonie `master` zinwentaryzowano 138 plików Lua, 57 VMT, 61 VTF i 9 MDL. Są to liczby z kopii sprawdzonej tego dnia; test wymaga obecności zasobów i co najmniej 100 plików Lua, ale nie porównuje ich z kompletnym manifestem wersji.

## Pozostałe warstwy w CI

W `.github/workflows/qa.yml` skonfigurowano dodatkowo lint GLua przez GLuaFixer oraz E2E startu dedykowanego serwera Garry’s Mod z gamemodem `prop_hunt`. Te dwa joby **nie zostały uruchomione lokalnie**: w środowisku nie ma poleceń `glualint` ani `srcds`/SteamCMD. Sam plik workflow nie jest dowodem, że joby zakończyły się sukcesem na GitHub Actions; statusu zdalnego uruchomienia nie zebrano w tym raporcie.

## Czy testy obejmują cały projekt?

**Nie w znaczeniu pełnego testu wszystkich zachowań i wszystkich plików projektu.** Testy integralności przeglądają szeroko pliki Lua i wybrane zasoby, ale część asercji sprawdza wyłącznie obecność albo liczbę plików. Nie weryfikują semantyki każdego skryptu, wszystkich odwołań do dźwięków/modeli, poprawności binarnych assetów, każdej konfiguracji ani wszystkich kluczy tłumaczeń.

Serwerowe E2E jest testem startowym: sprawdza załadowanie gamemodu i podstawowych globali po uruchomieniu mapy. Nie uruchamia klienta, interfejsu, sterowania, sieciowej sesji dwóch graczy ani kompletnej rundy. Szablony w `templates/` i ustawienia w `cfg/` przechodzą część kontroli strukturalnych, ale nie są wykonywane przez ten scenariusz.

Wynik **6/6 i 5/5 potwierdza zaliczenie uruchomionych testów integralności** na wskazanych commitach. Nie stanowi gwarancji bezbłędności całego projektu. Aby zwiększyć pokrycie runtime, potrzebne są testy klienta gry i scenariusze wieloosobowe, testy konfiguracji oraz walidatory wszystkich klas assetów. Poza lokalnym zakresem pozostaje również uzyskanie wyników jobów CI GLuaFixer i Garry’s Mod.
