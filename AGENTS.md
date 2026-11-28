# Repository instructions

[Polish below](#polish-version)

## Scope and decisions

- Treat the local `task.md` as the primary assignment specification. Raise ambiguities, including mathematical ones, with the user before making implementation decisions.
- Distinguish mandatory requirements, optional extensions and your own design decisions. Proceed to subsequent stages after the user approves them.
- Preserve the completed Lab 1–3 solutions and their methodology unless the user explicitly requests a modification. Keep existing comments, file and directory names, results and reports.
- Agree on the Lab 4 methodology before implementing it. Use winner-takes-all competitive learning as specified, updating only the winning neuron. Follow the [reporting conventions](docs/report_conventions.md) when preparing the report.

## Code, environment and experiments

- Implement algorithms from scratch, primarily with NumPy. Prioritise mathematical correctness, readability and reproducibility.
- Keep the architecture simple and the complexity appropriate for master's-level Data Science labs. Use meaningful English identifiers that follow Python conventions.
- Write documentation, comments, docstrings, plot labels, user messages and proposed commit messages in Polish. Maintain English translations alongside the Polish text in README.md and AGENTS.md. Use UTF-8. Explain significant mathematical operations in comments.
- Use controlled random seeds where appropriate. Derive metrics, results and plots from experiments that were actually run. Do not present earlier results as new research.
- Justify additional dependencies and maintain compatibility with Windows, PowerShell and VS Code.
- Check the effects of importing and running scripts. Importing the Lab 1 and 3 scripts starts experiments. The MADALINE experiment runner recreates working directories and overwrites its report. Use static analysis for syntax checks. Agree with the user before overwriting or deleting results.

## Authorship and handoff

- Maintain the Lab 4 report in the LaTeX source `lab04_som/Zadanie_4_SOM.tex`. Generate the PDF from that source. After compilation, check page layout, equations, tables, references and plots. Use relative paths to assets in the Lab 4 directory.
- Labs 1–3 are team work. Lab 4 is the repository owner's individual work. Preserve the original authorship information. Do not copy personal data from the reports into new documents.
- Do not assume a co-author has agreed to distribution. Obtain explicit permission before publishing materials, adding a licence, committing or pushing.
- Close each stage with a summary of changes, decisions, validation and known limitations. Distinguish static validation, environment checks, execution tests and mathematical verification.

<a id="polish-version"></a>

# Instrukcje pracy w repozytorium

## Zakres i uzgodnienia

- Traktuj lokalny `task.md` jako podstawową specyfikację zadania. Zgłaszaj użytkownikowi niejednoznaczności, w tym matematyczne, przed podjęciem decyzji implementacyjnej.
- Rozróżniaj wymagania obowiązkowe, rozszerzenia opcjonalne i własne decyzje projektowe. Kolejne etapy realizuj po akceptacji użytkownika.
- Ukończone rozwiązania 1–3 i ich metodologię zachowuj bez zmian, chyba że użytkownik wyraźnie zleci modyfikację. Zachowuj istniejące komentarze, nazwy plików i katalogów oraz wyniki i sprawozdania.
- Uzgodnij metodologię zadania 4 przed rozpoczęciem implementacji. Stosuj uczenie konkurencyjne WTA opisane w specyfikacji z aktualizacją wyłącznie neuronu zwycięskiego. Przy opracowywaniu sprawozdania korzystaj z [konwencji raportowania](docs/report_conventions.md).

## Kod, środowisko i eksperymenty

- Implementuj algorytmy od podstaw, przede wszystkim w NumPy. Priorytetem są poprawność matematyczna, czytelność i odtwarzalność.
- Utrzymuj prostą architekturę i złożoność odpowiednią dla laboratoriów magisterskich Data Science. Stosuj znaczące angielskie nazwy zgodne z konwencjami Pythona.
- Dokumentację, komentarze i docstringi, opisy wykresów, komunikację z użytkownikiem oraz propozycje commitów przygotowuj po polsku. W README.md i AGENTS.md utrzymuj angielskie tłumaczenie obok wersji polskiej. Używaj UTF-8. Wyjaśniaj w komentarzach istotne operacje matematyczne.
- Stosuj kontrolowane ziarna losowości tam, gdzie jest to uzasadnione. Twórz metryki, wyniki i wykresy na podstawie rzeczywiście przeprowadzonych eksperymentów. Nie przedstawiaj wcześniejszych wyników jako nowych badań.
- Uzasadniaj dodatkowe biblioteki i utrzymuj zgodność z Windows, PowerShell i VS Code.
- Sprawdzaj skutki importu i uruchomienia skryptów. W zadaniach 1 i 3 import rozpoczyna eksperymenty. Skrypt zbiorczy MADALINE odtwarza katalogi robocze i nadpisuje raport. Do kontroli składni używaj analizy statycznej. Operacje nadpisujące lub usuwające wyniki uzgadniaj z użytkownikiem.

## Autorstwo i zakończenie pracy

- Sprawozdanie zadania 4 rozwijaj w źródle LaTeX `lab04_som/Zadanie_4_SOM.tex`. PDF generuj z tego źródła i po kompilacji sprawdzaj układ stron, wzory, tabele, odnośniki i wykresy. Używaj względnych ścieżek do materiałów z katalogu zadania 4.
- Zadania 1–3 są pracą zespołową, a zadanie 4 pracą indywidualną właściciela repozytorium. Zachowuj oryginały oznaczeń autorstwa. Nie przenoś danych osobowych ze sprawozdań do nowych dokumentów.
- Nie zakładaj zgody współautora na dystrybucję. Nie publikuj materiałów, nie dodawaj licencji i nie wykonuj commitów ani push bez wyraźnej zgody.
- Kończ etap listą zmian, decyzji, wykonanych walidacji i znanych ograniczeń. Rozróżniaj weryfikację statyczną, środowisko, testy wykonania i weryfikację matematyczną.
