# Zadanie 3 – Uczenie perceptronu wielowarstwowego

## Cel
Implementacja propagacji wstecznej dla wskazanego perceptronu wielowarstwowego o charakterze autoasocjacyjnym oraz zbadanie roli biasów warstwy wyjściowej.

## Architektura i dane
- 4 jednostki kopiujące na wejściu, 2 liniowe neurony ukryte, 4 neurony wyjściowe z sigmoidalną funkcją aktywacji i wejściami bias.
- Cztery binarne pary uczące (x, z) o identycznych wejściach i wyjściach oczekiwanych: [1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1].
- Uczenie zgodne z algorytmem 2.1 wykładu 2 i architekturą z punktu 2.2.

## Eksperymenty i rezultaty
Nauczyć sieć odtwarzania czterech wzorców wejściowych. Porównać uczenie z biasami i bez biasów warstwy wyjściowej. Ustalić, czy skuteczne uczenie bez biasów jest możliwe, oraz intuicyjnie wyjaśnić ich rolę. Przedstawić wyniki i odpowiedzi w sprawozdaniu.

Źródło: specyfikacja zadania 3; wykład 2, rozdział 2. Opis przeredagowany na potrzeby projektu.
