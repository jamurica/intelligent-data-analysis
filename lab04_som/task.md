# Zadanie 4 – Kompresja obrazów w skali szarości za pomocą SOM

## Cel
Implementacja sieci samoorganizującej zgodnie z metodą omawianą na wykładzie oraz zbadanie zależności między stopniem kompresji (CR) a jakością zrekonstruowanego obrazu (PSNR). Zadanie egzaminacyjne jest w tym repozytorium traktowane jako zadanie 4.

## Wymagane eksperymenty
- Wykorzystać przynajmniej jeden z dostarczonych obrazów 128 × 128 px w skali szarości. Lokalne pliki PNG: `cameraman.png`, `peppers.png`, `zelda.png` (w instrukcji występują wersje BMP).
- Zastosować niepokrywające się bloki (ramki) 2 × 2 px i zbadać początkowe liczby neuronów: 4, 8, 16, 32, 64, 128, 256.
- Sugerowane parametry: 20 epok, stała kwantyzacji q = 10, współczynnik uczenia eta = 0,2.
- Dla każdej początkowej liczby neuronów przeprowadzić uczenie, kodowanie i dekodowanie obrazu, obliczyć CR i PSNR oraz przedstawić ich zależność na wykresie.
- Opcjonalnie zbadać wpływ rozmiaru ramki, q lub rozdzielczości obrazu.

## Metoda z wykładu (odniesienie techniczne do późniejszego projektu)
Wykład opisuje jednowarstwową sieć konkurencyjną typu Winner Takes All (WTA), a nie standardową dwuwymiarową mapę Kohonena z aktualizacją sąsiedztwa. Ramki należy spłaszczyć do wektorów, zachować ich normy euklidesowe i znormalizować wektory niezerowe. Wektory wag inicjalizować losowo w przedziale [-1, 1] i normalizować. Dla każdego wzorca uczącego wybrać neuron maksymalizujący iloczyn skalarny, zaktualizować wyłącznie jego wagi według `w += eta * (x - w)` i znormalizować zaktualizowany wektor. Po uczeniu usunąć neurony, których wag nigdy nie aktualizowano.

Przy kodowaniu przechowywać wektory wag pozostałych neuronów W, indeksy zwycięzców L i skwantowane pierwotne normy ramek T (najbliższa liczba całkowita do normy / q). Rekonstruować każdą ramkę za pomocą odpowiedniego wektora słownika: `q * T[k] * W[L[k]]`, a następnie złożyć obraz.

Dla obrazu 8-bitowego w skali szarości PSNR = 10 log10(255^2 / MSE). Teoretyczny model CR z wykładu wykorzystuje liczbę bitów surowych pikseli podzieloną przez łączny koszt bitowy W, L i T, a nie fizyczny rozmiar pliku PNG. Dla obrazu N × N, boku ramki n, K pozostałych neuronów i B = (N/n)^2 ramek ogólny wzór przyjmuje 8*K*n^2 bitów dla W oraz B pomnożone przez szerokości bitowe L i T (wyznaczane z K-1 i max(T)).

## Kwestie do rozstrzygnięcia przed implementacją
- Przykład obliczeniowy z wykładu przyjmuje 5 bitów na wagę, natomiast wzór ogólny 8. Punktem wyjścia jest założenie 8-bitowe ze wzoru ogólnego; alternatywę należy udokumentować osobno i uzgodnić sposób modelowania kwantyzacji wag.
- Ustalić obsługę ramek o zerowej normie, tablic norm zawierających same zera, słownika z jednym neuronem, zaokrąglania i ograniczania wartości pikseli oraz MSE = 0. Są to decyzje implementacyjne, a nie dodatkowe wymagania uczelniane.
- Wykorzystanie wszystkich trzech obrazów jest proponowanym rozszerzeniem, a nie obowiązkiem. Nie rozpoczynać implementacji przed uzgodnieniem projektu.

Źródło: zadanie egzaminacyjne; wykład 3, punkty 2.1–2.3.1, algorytmy 2.1 i 2.2, równania 2.3 i 2.4. Opis przeredagowany na potrzeby projektu.
