# Instrukcje pracy w repozytorium

## Zakres i uzgodnienia

- Traktuj lokalny `task.md` jako podstawową specyfikację zadania. Zgłaszaj użytkownikowi niejednoznaczności, w tym matematyczne, przed podjęciem decyzji implementacyjnej.
- Rozróżniaj wymagania obowiązkowe, rozszerzenia opcjonalne i własne decyzje projektowe. Kolejne etapy realizuj po akceptacji użytkownika.
- Ukończone rozwiązania 1–3 i ich metodologię zachowuj bez zmian, chyba że użytkownik wyraźnie zleci modyfikację. Zachowuj istniejące komentarze, nazwy plików i katalogów oraz wyniki i sprawozdania.
- Uzgodnij metodologię zadania 4 przed rozpoczęciem implementacji. Stosuj uczenie konkurencyjne WTA opisane w specyfikacji z aktualizacją wyłącznie neuronu zwycięskiego. Przy opracowywaniu sprawozdania korzystaj z [konwencji raportowania](docs/report_conventions.md).

## Kod, środowisko i eksperymenty

- Implementuj algorytmy od podstaw, przede wszystkim w NumPy. Priorytetem są poprawność matematyczna, czytelność i odtwarzalność.
- Utrzymuj prostą architekturę i złożoność odpowiednią dla laboratoriów magisterskich Data Science. Stosuj znaczące angielskie nazwy zgodne z konwencjami Pythona.
- Dokumentację, komentarze i docstringi, opisy wykresów, komunikację z użytkownikiem oraz propozycje commitów przygotowuj po polsku. Używaj UTF-8. Wyjaśniaj w komentarzach istotne operacje matematyczne.
- Stosuj kontrolowane ziarna losowości tam, gdzie jest to uzasadnione. Twórz metryki, wyniki i wykresy na podstawie rzeczywiście przeprowadzonych eksperymentów. Nie przedstawiaj wcześniejszych wyników jako nowych badań.
- Uzasadniaj dodatkowe biblioteki i utrzymuj zgodność z Windows, PowerShell i VS Code.
- Sprawdzaj skutki importu i uruchomienia skryptów. W zadaniach 1 i 3 import rozpoczyna eksperymenty. Skrypt zbiorczy MADALINE odtwarza katalogi robocze i nadpisuje raport. Do kontroli składni używaj analizy statycznej. Operacje nadpisujące lub usuwające wyniki uzgadniaj z użytkownikiem.

## Autorstwo i zakończenie pracy

- Zadania 1–3 są pracą zespołową, a zadanie 4 pracą indywidualną właściciela repozytorium. Zachowuj oryginały oznaczeń autorstwa. Nie przenoś danych osobowych ze sprawozdań do nowych dokumentów.
- Nie zakładaj zgody współautora na dystrybucję. Nie publikuj materiałów, nie dodawaj licencji i nie wykonuj commitów ani push bez wyraźnej zgody.
- Kończ etap listą zmian, decyzji, wykonanych walidacji i znanych ograniczeń. Rozróżniaj weryfikację statyczną, środowisko, testy wykonania i weryfikację matematyczną.
