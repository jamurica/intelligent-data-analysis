# Inteligentna Analiza Danych

Repozytorium obejmuje laboratoria z przedmiotu Inteligentna Analiza Danych na studiach magisterskich z Informatyki Stosowanej (specjalizacja Data Science) na Politechnice Łódzkiej. Porządkuje wcześniejsze rozwiązania i materiały do indywidualnego zadania egzaminacyjnego.

Sztuczne sieci neuronowe przetwarzają sygnały za pomocą jednostek połączonych wagami. Dobór wag lub ich aktualizacja zależy od celu zadania, np. dopasowania odpowiedzi neuronu, rozpoznania wzorca lub reprezentacji bloków obrazu. Algorytmy laboratoriów są implementowane samodzielnie w Pythonie, z użyciem NumPy do obliczeń tablicowych.

## Zakres

| Nr | Zadanie | Algorytm | Główne zagadnienia | Status | Charakter | Katalog |
|---|---|---|---|---|---|---|
| 1 | Uczenie neuronu liniowego | Reguła delta, korekta po każdym wzorcu | MSE, inicjalizacja wag, układy równań liniowych | Ukończone | Zespołowy | [Lab 1](lab01_linear_neuron/) |
| 2 | Rozpoznawanie znaków | MADALINE z wagami równymi znormalizowanym wzorcom i wyborem zwycięzcy | OCR, podobieństwo kosinusowe, szum, krój i położenie znaków | Ukończone | Zespołowy | [Lab 2](lab02_madaline_ocr/) |
| 3 | Uczenie perceptronu wielowarstwowego | Propagacja wsteczna | Autoasocjacja 4–2–4, bias, krok uczenia, online i batch | Ukończone | Zespołowy | [Lab 3](lab03_mlp/) |
| 4 | Kompresja obrazów w skali szarości | Uczenie konkurencyjne WTA zgodnie ze specyfikacją SOM | Ramki, słownik wektorów, kwantyzacja norm, CR i PSNR | Wariant podstawowy wykonany | Indywidualny | [Lab 4](lab04_som/) |

## Struktura i sprawozdania

- [Lab 1](lab01_linear_neuron/) zawiera specyfikację, skrypt i sprawozdanie PDF. Skrypt wypisuje wagi oraz końcowe MSE i zapisuje trzy wykresy `wykres_N*_M*.png`. Osobnych PNG z tego laboratorium obecnie brak.
- [Lab 2](lab02_madaline_ocr/) zawiera specyfikację, generator znaków, klasyfikator, skrypt zbiorczy `test.py` i sprawozdanie PDF. Skrypt zbiorczy generuje obrazy i ich opisy w `experiments/` oraz tabele skuteczności, średniego podobieństwa i przykładowe wyjście klasyfikatora w `Raport.txt`. Te pliki robocze powstają przy uruchomieniu.
- [Lab 3](lab03_mlp/) zawiera specyfikację, skrypt, sprawozdanie PDF, źródło LaTeX, bibliografię BibTeX i cztery wykresy PNG. Skrypt wypisuje m.in. odpowiedzi, błędy i liczby poprawnie odtworzonych wzorców oraz zapisuje krzywe uczenia i wykres przestrzeni ukrytej. Pliki LaTeX, BibTeX i wykresy leżą bezpośrednio w katalogu laboratorium.
- [Lab 4](lab04_som/) zawiera specyfikację, skrypt [som.py](lab04_som/som.py), trzy obrazy wejściowe i wyniki badania podstawowego dla `cameraman.png`.
- [Dokumentacja](docs/report_conventions.md) opisuje konwencje sprawozdań. Pliki [AGENTS.md](AGENTS.md), [requirements.txt](requirements.txt) i [.gitignore](.gitignore) zawierają instrukcje pracy, zależności i reguły ignorowania.

## Technologie i środowisko

NumPy służy do obliczeń, Matplotlib do wykresów w zadaniach 1 i 3, OpenCV (`cv2`) do przetwarzania PNG w zadaniu 2, a Pillow (`PIL`) do renderowania znaków TrueType. Źródło sprawozdania MLP wykorzystuje LaTeX i BibTeX.

W PowerShell, w katalogu głównym repozytorium:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

W lokalnym środowisku sprawdzono Python 3.13.4. Jeśli PowerShell blokuje aktywację, wywołaj `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` i używaj tego interpretera bez aktywacji. W VS Code z rozszerzeniem Python otwórz katalog główny, wybierz polecenie **Python: Select Interpreter** i wskaż `.venv\Scripts\python.exe`. Katalog roboczy ustaw w terminalu według instrukcji poniżej.

## Uruchamianie laboratoriów

Polecenia dla laboratoriów 1–3 wynikają z analizy statycznej. Każdy blok zaczyna się w katalogu głównym z aktywnym środowiskiem. Bez aktywacji po zmianie katalogu zastąp `python` przez `..\.venv\Scripts\python.exe`.

### Zadanie 1

```powershell
Set-Location lab01_linear_neuron
python .\Zadanie1_Neuron.py
```

Dane treningowe powstają w skrypcie. Eksperymenty ruszają także podczas importu. Ścieżki wykresów są względne wobec bieżącego katalogu, a pliki o tych samych nazwach zostaną nadpisane.

### Zadanie 2

```powershell
Set-Location lab02_madaline_ocr
python .\test.py
```

Uruchom skrypt zbiorczy tylko wtedy, gdy można usunąć i odtworzyć podkatalogi `experiments/` oraz nadpisać `Raport.txt`. Skrypt importuje dwa sąsiednie moduły i wywołuje `madaline_ocr.py` przez ścieżkę względną w podprocesie. Wymaga Times New Roman (`times.ttf` w katalogu roboczym lub `C:/Windows/Fonts/times.ttf`). Opcjonalne porównanie krojów wymaga Consolas (`consolas.ttf` lokalnie lub `C:/Windows/Fonts/consola.ttf`).

Generator i OCR można uruchamiać oddzielnie. Poniższy przykład tworzy pojedynczy wzorzec w nowym katalogu roboczym i klasyfikuje go względem niego samego.

```powershell
Set-Location lab02_madaline_ocr
python .\font_generator.py 128 128 28 10 'C:/Windows/Fonts/times.ttf' a 0 experiments/przyklad 0
python .\madaline_ocr.py experiments/przyklad experiments/przyklad
```

Każda ścieżka przekazana do OCR wskazuje na katalog z plikiem `description.txt` i odpowiadającymi mu obrazami PNG o zgodnych wymiarach. Generator nadpisuje PNG o nazwie znaku i dopisuje opis, więc ponowne użycie katalogu może zdublować wpisy. Parametry opcjonalne generatora to ziarno i flaga `--center`.

### Zadanie 3

```powershell
Set-Location lab03_mlp
python .\Zadanie3_MLP.py
```

Cztery wzorce są zapisane w skrypcie. Skrypt uruchamia eksperymenty także przy imporcie. W katalogu laboratorium uruchomienie nadpisze cztery istniejące wykresy. Aby je zachować, użyj innego katalogu roboczego i podaj pełną ścieżkę do skryptu.

## Ograniczenia i odtwarzalność

- Kod ma formę samodzielnych skryptów. W zadaniach 1 i 3 klasy opisują model, a eksperymenty znajdują się na poziomie modułu. Zadanie 2 rozdziela operacje na funkcje i używa bloków `__main__`. W kodzie dominują angielskie nazwy i polskie komentarze, a parametry badań zapisano w skryptach.
- Do powtórzenia OCR istotne są pliki czcionek, sposób rasteryzacji i wersje bibliotek. Poziom szumu oznacza prawdopodobieństwo odwrócenia pojedynczego piksela. Miara pewności jest podobieństwem kosinusowym dla niezerowych wektorów.
- Eksperymenty kontrolują ziarna losowości, natomiast samodzielne uruchomienie generatora znaków bez ziarna korzysta z losowego stanu początkowego. `requirements.txt` obejmuje bezpośrednie zależności bez przypiętych wersji.
- Odtworzenie PDF zadania 3 z LaTeX wymaga rozwiązania odwołania listingu do nieobecnej lokalnie nazwy pliku. Odpowiadający mu skrypt znajduje się w tym katalogu pod nazwą `Zadanie3_MLP.py`.

## Zadanie 4

Trzy obrazy PNG dają się odczytać. Każdy ma rozdzielczość 128 × 128 px i 8-bitowe indeksy palety (tryb `P` w Pillow). Użyte kolory są odcieniami szarości bez przezroczystości. Indeksy palety nie muszą odpowiadać wartościom jasności.

[Specyfikacja](lab04_som/task.md) przewiduje co najmniej jeden obraz, niepokrywające się ramki 2 × 2 px i siedem początkowych liczebności sieci od 4 do 256. Dla `cameraman.png` użyto 20 epok, kroku 0,2, stałej kwantyzacji 10 i ziarna 0. Ramki przebiegano wierszami. Zwycięzców kodowania wyznaczono na wagach zmiennoprzecinkowych. Słownik skwantowano przez pomnożenie wag przez 127 i zaokrąglenie. Dekoder dzieli zapisane składowe przez 127, rekonstruuje ramki, a następnie zaokrągla i ogranicza piksele do zakresu 0–255.

CR uwzględnia 8 bitów na każdą składową słownika i szerokości bitowe indeksów oraz skwantowanych norm. To modelowy koszt danych bez nagłówka i narzutu kontenera. PSNR dotyczy obrazu zrekonstruowanego ze skwantowanego słownika. Przy połówkach zastosowano zaokrąglanie do parzystej. Zerowe ramki pomija się w treningu, remis wygrywa pierwszy neuron, a pola o jedynej możliwej wartości zero kosztują w modelu 0 bitów. Czarny obraz otrzymuje jeden zerowy wpis słownika i PSNR równy nieskończoności.

Aby powtórzyć badanie, uruchom polecenie z głównego katalogu. Podaj nazwę nowego katalogu wyników.

```powershell
.\.venv\Scripts\python.exe .\lab04_som\som.py --wyniki .\lab04_som\powtorzenie_cameraman
```

Skrypt zapisuje tabelę CSV, wykres i siedem rekonstrukcji PNG. Argument `--obraz` wskazuje inny obraz 128 × 128 px. [Tabela wyników](lab04_som/wyniki_cameraman/wyniki.csv) i [wykres CR–PSNR](lab04_som/wyniki_cameraman/cr_psnr.png) pokazują, że w badanym przebiegu wzrost liczby neuronów startowych z 4 do 256 podniósł PSNR z 22,29 do 27,90 dB, a CR spadł z 4,56 do 2,85.

## Autorstwo

Zadania 1–3 zostały zrealizowane w ramach dwuosobowej współpracy akademickiej. Zadanie 4 stanowi indywidualny projekt egzaminacyjny.
