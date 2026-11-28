# Konwencje sprawozdań laboratoryjnych

Podsumowanie opiera się na trzech sprawozdaniach PDF (5, 6 i 9 stron), kodzie laboratoriów 1–3 oraz źródle LaTeX, bibliografii i czterech wykresach zadania 3.

## Wspólny układ

1. **Cel zadania.** Sformułuj pytania, na które odpowiadają eksperymenty.
2. **Wstęp teoretyczny.** Opisz konkretny model, dane, główne równania i metryki. Definiuj symbole przy pierwszym użyciu, numeruj równania przywoływane w tekście i podaj źródło algorytmu. Dotychczasowe raporty stosują indeksy do oznaczania wzorców, warstw i składowych wektorów oraz rozróżniają skalary, wektory i macierze.
3. **Eksperymenty i wyniki.** Podaj wspólną konfigurację, a dla każdego badania opisz założenia, przebieg, rezultat i jego interpretację. Wyjaśnij dobór zmiennych, wartości stałych, liczby prób, ziaren i punktów odniesienia. Przywołuj numerowane tabele, rysunki i równania w tekście. Tabele pokazują wartości końcowe, a wykresy przebieg lub zależność między metrykami. Osie, jednostki, skalę i znaczenie serii opisuj po polsku.
4. **Wnioski.** Odpowiedz na pytania z celu, wskazując konkretne obserwacje i mechanizm, który może je wyjaśniać. Ogranicz siłę wniosku do badanego modelu, danych i zakresu parametrów. Podawaj warunki argumentów teoretycznych, np. rangę macierzy przy twierdzeniu o jednoznaczności rozwiązania.
5. **Załączniki i literatura.** Wskaż skrypty powiązane z badaniami. Dołącz krótkie listingi głównych operacji i źródła metody. Przed składaniem sprawdź odwołania do plików, rysunków i bibliografii.

## Różnice między zadaniami

| Zadanie | Metodologia i dobór parametrów | Wyniki i sposób interpretacji |
|---|---|---|
| Neuron liniowy | Trzy relacje liczby wag do liczby wzorców. Pięć inicjalizacji przy stałym zbiorze wewnątrz przypadku, szum w wyjściu oczekiwanym przy nadokreśleniu. Parametry i ziarna odpowiadają skryptowi. | Tabele wag startowych i końcowych oraz końcowego MSE. Wykresy błędu po epokach na skali logarytmicznej. Raport łączy dopasowanie i zależność od startu z rozwiązywalnością układu. Załącznik pokazuje klasę neuronu. |
| MADALINE OCR | Pięć liter i test kontrolny bez szumu. Dla dodatnich poziomów szumu 20 realizacji. Rozszerzenie porównuje dwa kierunki zmiany kroju, przy stałym położeniu i po centrowaniu. Teoria łączy podobieństwo kosinusowe z oczekiwanym wpływem odwracania pikseli. | Przykładowe obrazy, tabele skuteczności i średniego podobieństwa, wynik pojedynczej realizacji i wykresy z poziomem odniesienia dla losowego zgadywania. Raport tłumaczy pomyłki nakładaniem pikseli. Generator, OCR i skrypt zbiorczy odpowiadają etapom badania. Kod zbiorczy zapisuje dane i raport tekstowy, a skryptu przygotowującego wykresy z PDF nie znaleziono. |
| MLP | Cztery wzorce jednostkowe, sieć 4–2–4. Porównanie z biasem i bez dla pięciu ziaren, zmiany kroku przy tych samych wagach startowych oraz porównanie online i batch. Teoria opisuje przepływ sygnału, delty warstw, funkcję błędu i geometrię progów. | Tabele parametrów, wyjść, kodów ukrytych i czasu dojścia do progu błędu. Cztery wykresy z kodu są wskazane w LaTeX. Wnioski łączą krzywe i tabele z geometrią przestrzeni ukrytej i nasycaniem sigmoidy. Bibliografia obejmuje wykład, propagację wsteczną i NumPy. Listing w LaTeX odwołuje się do nieobecnej nazwy skryptu, którego odpowiednik to `Zadanie3_MLP.py`. |

Zadanie 1 ma jeden model i trzy przypadki tego samego badania. Zadanie 2 dokłada przetwarzanie obrazów i kontrolę czynników wpływających na OCR. Zadanie 3 ma najbardziej rozbudowaną teorię i interpretację, przy czterech jawnych wzorcach i niewielkim modelu.

Ekstrakcja tekstu spłaszcza ułamki, indeksy i kolumny tabel, a treść rysunków jest osadzona graficznie. Układ stron i wykresów sprawdzono na renderach, a zapis notacji MLP dodatkowo w źródle LaTeX. Raport zadania 1 zawiera nierozwiązane odwołanie bibliograficzne do NumPy.

## Zastosowanie w zadaniu 4

Po zatwierdzeniu metodologii zdefiniuj sposób liczenia CR i PSNR, koszt słownika, indeksów i norm oraz odróżnij liczby neuronów przed i po uczeniu. Zapisz parametry, użyte obrazy i sposób zapewnienia powtarzalności. Przy tabeli i wykresie CR–PSNR wskaż konfiguracje odpowiadające punktom oraz opisz obserwowany kompromis. Powiąż wyniki z poleceniem uruchomienia i wersją kodu. Wykorzystuj wcześniejsze raporty jako wzorzec formy.
