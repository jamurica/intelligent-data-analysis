# Intelligent Data Analysis

[Polish below](#polish-version)

This repository contains lab work for the Intelligent Data Analysis course in the Applied Computer Science master's programme (Data Science specialisation) at Lodz University of Technology. It brings together earlier solutions and materials for an individual exam project.

Artificial neural networks process signals through units connected by weights. How those weights are chosen or updated depends on the task, such as fitting a neuron's response, recognising a pattern, or representing image blocks. The lab algorithms are implemented from scratch in Python, with NumPy for array computations.

## Scope

| No. | Assignment | Algorithm | Main topics | Status | Work | Folder |
|---|---|---|---|---|---|---|
| 1 | Training a linear neuron | Delta rule, with updates after each pattern | MSE, weight initialisation, systems of linear equations | Complete | Team | [Lab 1](lab01_linear_neuron/) |
| 2 | Character recognition | MADALINE with normalised templates as weights and winner selection | OCR, cosine similarity, noise, typeface and character position | Complete | Team | [Lab 2](lab02_madaline_ocr/) |
| 3 | Training a multilayer perceptron | Backpropagation | 4–2–4 autoassociation, bias, learning rate, online and batch updates | Complete | Team | [Lab 3](lab03_mlp/) |
| 4 | Grayscale image compression | Winner-takes-all competitive learning as specified for the SOM | Blocks, vector codebook, norm quantisation, CR and PSNR | Core implementation complete | Individual | [Lab 4](lab04_som/) |

## Repository layout and reports

- [Lab 1](lab01_linear_neuron/) contains the specification, script and PDF report. The script prints the weights and final MSE and saves three plots named `wykres_N*_M*.png`. The individual plot files are currently absent.
- [Lab 2](lab02_madaline_ocr/) contains the specification, character generator, classifier, experiment runner `test.py` and PDF report. The runner generates images and descriptions in `experiments/` and writes accuracy tables, mean similarity and sample classifier output to `Raport.txt`. These working files are generated at runtime.
- [Lab 3](lab03_mlp/) contains the specification, script, PDF report and four PNG plots. The LaTeX source and BibTeX bibliography are available in the local working copy. The script prints outputs, errors and counts of correctly reconstructed patterns, and saves learning curves and a hidden-space plot.
- [Lab 4](lab04_som/) contains the specification, [Mirowski_Zadanie_4_SOM.py](lab04_som/Mirowski_Zadanie_4_SOM.py), three input images, results for all three images, and the [exam report](lab04_som/Mirowski_Zadanie_4_SOM.pdf) with its [LaTeX source](lab04_som/Mirowski_Zadanie_4_SOM.tex).
- The [report guidelines](docs/report_conventions.md) describe the reporting conventions. [AGENTS.md](AGENTS.md), [requirements.txt](requirements.txt) and [.gitignore](../.gitignore) contain working instructions, dependencies and ignore rules.

## Tools and environment

NumPy handles numerical computations. Matplotlib produces plots, OpenCV (`cv2`) processes PNG files in Lab 2, and Pillow (`PIL`) renders TrueType characters. The MLP report source uses LaTeX and BibTeX.

From the project root in PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r Part1/requirements.txt
python -m pip check
```

Python 3.13.4 was checked in the local environment. If PowerShell blocks activation, run `.\.venv\Scripts\python.exe -m pip install -r Part1/requirements.txt` and use that interpreter directly. In VS Code with the Python extension, open the project root, run **Python: Select Interpreter**, and select `.venv\Scripts\python.exe`. Set the working directory in the terminal as shown below.

## Running the labs

The Lab 1–3 commands are based on static review. Start each block from the project root with the virtual environment active. Without activation, replace `python` with `..\..\.venv\Scripts\python.exe` after changing into the lab directory.

### Lab 1

```powershell
Set-Location Part1/lab01_linear_neuron
python .\Zadanie1_Neuron.py
```

The script generates its training data. Importing the module also starts the experiments. Plot paths are relative to the current working directory, and existing files with the same names are overwritten.

### Lab 2

```powershell
Set-Location Part1/lab02_madaline_ocr
python .\test.py
```

Run the experiment script only if it may delete and recreate subdirectories under `experiments/` and overwrite `Raport.txt`. It imports two neighbouring modules and launches `madaline_ocr.py` in a subprocess using a relative path. It requires Times New Roman (`times.ttf` in the working directory or `C:/Windows/Fonts/times.ttf`). The optional typeface comparison requires Consolas (`consolas.ttf` locally or `C:/Windows/Fonts/consola.ttf`).

The generator and OCR classifier can also run separately. This example generates one template in a new working directory and classifies it against itself.

```powershell
Set-Location Part1/lab02_madaline_ocr
python .\font_generator.py 128 128 28 10 'C:/Windows/Fonts/times.ttf' a 0 experiments/przyklad 0
python .\madaline_ocr.py experiments/przyklad experiments/przyklad
```

Each path passed to OCR must point to a directory containing `description.txt` and the corresponding PNG images with matching dimensions. The generator overwrites the PNG named after the character and appends a description. Reusing the directory can duplicate entries. The generator accepts an optional seed and the `--center` flag.

### Lab 3

```powershell
Set-Location Part1/lab03_mlp
python .\Zadanie3_MLP.py
```

The four patterns are embedded in the script. Importing the module starts the experiments. Running it in the lab directory overwrites the four existing plots. To keep them, use a different working directory and pass the full path to the script.

## Limitations and reproducibility

- The code consists of standalone scripts. Labs 1 and 3 define models as classes and run experiments at module level. Lab 2 uses functions and `__main__` guards. Most identifiers are English and most comments are Polish. Experiment parameters are defined in the scripts.
- Reproducing OCR depends on the font files, rasterisation and library versions. The noise level is the probability of flipping an individual pixel. The confidence measure is cosine similarity for nonzero vectors.
- The experiments control random seeds. Running the character generator separately without a seed uses a random initial state. `requirements.txt` lists direct dependencies without pinned versions.
- Rebuilding the Lab 3 PDF from LaTeX requires resolving a code listing that references an unavailable filename. The corresponding script is `Zadanie3_MLP.py` in the lab directory.

## Lab 4

The three readable PNG files are 128 × 128 pixels and use 8-bit palette indices (Pillow mode `P`). The palette entries used are grayscale with no transparency. Palette indices can differ from pixel intensities.

The [specification](lab04_som/task.md) calls for at least one image, non-overlapping 2 × 2 pixel blocks, and seven initial network sizes from 4 to 256. The `cameraman.png` run used 20 epochs, a learning rate of 0.2, a quantisation step of 10 and seed 0. Blocks were processed in row order. The encoder selected winners using floating-point weights. It quantised the codebook by multiplying the weights by 127 and rounding. The decoder divides the stored components by 127, reconstructs the blocks, and rounds and clips pixels to 0–255.

CR counts eight bits per codebook component and the bit widths of the indices and quantised norms. It models the data payload, excluding headers and container overhead. PSNR measures the image reconstructed from the quantised codebook. Ties in rounding go to the nearest even integer. Training skips zero blocks, and the first neuron wins a tie. Fields whose only possible value is zero cost zero bits in the model. An entirely black image uses one zero codebook entry and has infinite PSNR.

To reproduce the experiment, run this command from the project root and specify a new output directory.

```powershell
.\.venv\Scripts\python.exe .\Part1\lab04_som\Mirowski_Zadanie_4_SOM.py --wyniki .\Part1\lab04_som\powtorzenie_cameraman
```

The script saves a CSV table, a plot and seven PNG reconstructions. Use `--obraz` to select a different 128 × 128 image. The [results table](lab04_som/wyniki_cameraman/wyniki.csv) and [CR–PSNR plot](lab04_som/wyniki_cameraman/cr_psnr.png) show that increasing the initial neuron count from 4 to 256 raised PSNR from 22.29 to 27.90 dB and reduced CR from 4.56 to 2.85 in this run.

## Authorship

Assignments 1–3 were completed by a two-person academic team. Assignment 4 is an individual exam project.

<a id="polish-version"></a>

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
- [Lab 3](lab03_mlp/) zawiera specyfikację, skrypt, sprawozdanie PDF i cztery wykresy PNG. Źródło LaTeX i bibliografia BibTeX są dostępne lokalnie. Skrypt wypisuje m.in. odpowiedzi, błędy i liczby poprawnie odtworzonych wzorców oraz zapisuje krzywe uczenia i wykres przestrzeni ukrytej.
- [Lab 4](lab04_som/) zawiera specyfikację, skrypt [Mirowski_Zadanie_4_SOM.py](lab04_som/Mirowski_Zadanie_4_SOM.py), trzy obrazy wejściowe, wyniki dla wszystkich trzech obrazów oraz [sprawozdanie egzaminacyjne](lab04_som/Mirowski_Zadanie_4_SOM.pdf) ze [źródłem LaTeX](lab04_som/Mirowski_Zadanie_4_SOM.tex).
- [Dokumentacja](docs/report_conventions.md) opisuje konwencje sprawozdań. Pliki [AGENTS.md](AGENTS.md), [requirements.txt](requirements.txt) i [.gitignore](../.gitignore) zawierają instrukcje pracy, zależności i reguły ignorowania.

## Technologie i środowisko

NumPy służy do obliczeń, Matplotlib do wykresów, OpenCV (`cv2`) do przetwarzania PNG w zadaniu 2, a Pillow (`PIL`) do renderowania znaków TrueType. Źródło sprawozdania MLP wykorzystuje LaTeX i BibTeX.

W PowerShell, w katalogu głównym repozytorium:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r Part1/requirements.txt
python -m pip check
```

W lokalnym środowisku sprawdzono Python 3.13.4. Jeśli PowerShell blokuje aktywację, wywołaj `.\.venv\Scripts\python.exe -m pip install -r Part1/requirements.txt` i używaj tego interpretera bez aktywacji. W VS Code z rozszerzeniem Python otwórz katalog główny, wybierz polecenie **Python: Select Interpreter** i wskaż `.venv\Scripts\python.exe`. Katalog roboczy ustaw w terminalu według instrukcji poniżej.

## Uruchamianie laboratoriów

Polecenia dla laboratoriów 1–3 wynikają z analizy statycznej. Każdy blok zaczyna się w katalogu głównym z aktywnym środowiskiem. Bez aktywacji po zmianie katalogu zastąp `python` przez `..\..\.venv\Scripts\python.exe`.

### Zadanie 1

```powershell
Set-Location Part1/lab01_linear_neuron
python .\Zadanie1_Neuron.py
```

Dane treningowe powstają w skrypcie. Eksperymenty ruszają także podczas importu. Ścieżki wykresów są względne wobec bieżącego katalogu, a pliki o tych samych nazwach zostaną nadpisane.

### Zadanie 2

```powershell
Set-Location Part1/lab02_madaline_ocr
python .\test.py
```

Uruchom skrypt zbiorczy tylko wtedy, gdy można usunąć i odtworzyć podkatalogi `experiments/` oraz nadpisać `Raport.txt`. Skrypt importuje dwa sąsiednie moduły i wywołuje `madaline_ocr.py` przez ścieżkę względną w podprocesie. Wymaga Times New Roman (`times.ttf` w katalogu roboczym lub `C:/Windows/Fonts/times.ttf`). Opcjonalne porównanie krojów wymaga Consolas (`consolas.ttf` lokalnie lub `C:/Windows/Fonts/consola.ttf`).

Generator i OCR można uruchamiać oddzielnie. Poniższy przykład tworzy pojedynczy wzorzec w nowym katalogu roboczym i klasyfikuje go względem niego samego.

```powershell
Set-Location Part1/lab02_madaline_ocr
python .\font_generator.py 128 128 28 10 'C:/Windows/Fonts/times.ttf' a 0 experiments/przyklad 0
python .\madaline_ocr.py experiments/przyklad experiments/przyklad
```

Każda ścieżka przekazana do OCR wskazuje na katalog z plikiem `description.txt` i odpowiadającymi mu obrazami PNG o zgodnych wymiarach. Generator nadpisuje PNG o nazwie znaku i dopisuje opis, więc ponowne użycie katalogu może zdublować wpisy. Parametry opcjonalne generatora to ziarno i flaga `--center`.

### Zadanie 3

```powershell
Set-Location Part1/lab03_mlp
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
.\.venv\Scripts\python.exe .\Part1\lab04_som\Mirowski_Zadanie_4_SOM.py --wyniki .\Part1\lab04_som\powtorzenie_cameraman
```

Skrypt zapisuje tabelę CSV, wykres i siedem rekonstrukcji PNG. Argument `--obraz` wskazuje inny obraz 128 × 128 px. [Tabela wyników](lab04_som/wyniki_cameraman/wyniki.csv) i [wykres CR–PSNR](lab04_som/wyniki_cameraman/cr_psnr.png) pokazują, że w badanym przebiegu wzrost liczby neuronów startowych z 4 do 256 podniósł PSNR z 22,29 do 27,90 dB, a CR spadł z 4,56 do 2,85.

## Autorstwo

Zadania 1–3 zostały zrealizowane w ramach dwuosobowej współpracy akademickiej. Zadanie 4 stanowi indywidualny projekt egzaminacyjny.
