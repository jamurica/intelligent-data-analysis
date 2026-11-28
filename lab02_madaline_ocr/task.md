# Zadanie 2 – Rozpoznawanie znaków za pomocą sieci MADALINE

## Cel
Implementacja prostego systemu OCR rozpoznającego pojedyncze znaki i ocena jego odporności na zaszumienie obrazów.

## Wymagania
- Zaimplementować `font_generator.py w h x y font_file letter noise_level output_directory`. Generować binarny obraz pojedynczego znaku czcionki TrueType o wskazanym położeniu, rozdzielczości i procentowym poziomie losowego szumu. Zapisywać obraz jako `<letter>.png` i dopisywać wpis do `description.txt` w formacie np. `a.png:letter a, noise level 20%`.
- Zaimplementować `madaline_ocr.py train_directory test_directory`. Oba katalogi zawierają obrazy PNG i plik `description.txt`. Budować sieć na podstawie oznaczonych obrazów uczących zgodnie z metodą z rozdziału 4 wykładu 1. Rozpoznawać wzorce testowe, wybierając neuron o największej odpowiedzi, i wyświetlać etykietę testową, przewidywaną etykietę uczącą oraz miarę pewności.
- Miara pewności oznacza podobieństwo kosinusowe znormalizowanego wektora wejściowego i wektora wag zwycięzcy, a nie prawdopodobieństwo.
- Zbadać rozpoznawanie przy poziomach szumu 10%, 30%, 50% i 90%. Zweryfikować również poprawność przy 0% szumu dla odpowiadających sobie czystych wzorców.
- Przedstawić wyniki eksperymentów i wnioski zgodnie z wymaganiami dotyczącymi sprawozdania.

## Badanie opcjonalne
Porównać różne rodziny czcionek w zbiorze uczącym i testowym przy zmiennych poziomach szumu.

Źródło: specyfikacja zadania 2; wykład 1, rozdział 4; wykład 2, punkty 1.5–1.5.2. Opis przeredagowany na potrzeby projektu.
