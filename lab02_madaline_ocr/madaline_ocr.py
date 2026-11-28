import sys
import os
import numpy as np
import cv2

def load_dataset(directory):
    """Odczytuje plik description.txt oraz wczytuje odpowiadające mu pliki PNG.
    
    Zwraca listę słowników z kluczami: 'filename', 'label', 'vector' (wektor cech)."""
    desc_path = os.path.join(directory, "description.txt")
    if not os.path.exists(desc_path):
        raise FileNotFoundError(f"Nie znaleziono pliku opisu: {desc_path}")

    with open(desc_path, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()

    samples = []
    for line in lines:
        if not line.strip():
            continue
        if ':' not in line:
            print(f"Ostrzeżenie: pominięto błędną linię w {desc_path}: '{line}'",
                  file=sys.stderr)
            continue
 
        # split z maxsplit=1 - etykieta może zawierać dwukropek
        filename, label = (part.strip() for part in line.split(':', 1))
 
        img_path = os.path.join(directory, filename)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            print(f"Ostrzeżenie: nie można wczytać obrazu {img_path} - pominięto",
                  file=sys.stderr)
            continue
 
        # Binaryzacja; piksele znaku (czarne = 0) -> 1, tło -> 0
        _, img_bin = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY)
        vec = (img_bin == 0).astype(np.float64).flatten()
 
        # Normalizacja do długości jednostkowej (||x|| = 1)
        norm = np.linalg.norm(vec)
        if norm > 0:
            vec = vec / norm
 
        samples.append({'filename': filename, 'label': label, 'vector': vec})
 
    return samples
 
 
def build_network(train_samples):
    """Budowa MADALINE: wagi k-tego neuronu = znormalizowany wzorzec k.
 
    Zwraca (macierz wag W o kształcie (k, N), lista etykiet neuronów).
    """
    if not train_samples:
        raise ValueError("Brak wzorców treningowych - nie można zbudować sieci.")
    weights = np.array([s['vector'] for s in train_samples])
    labels = [s['label'] for s in train_samples]
    return weights, labels
 
 
def recognize(train_directory, test_directory):
    """Zwraca listę krotek (etykieta_testowa, etykieta_zwycięzcy, confidence)."""
    weights, train_labels = build_network(load_dataset(train_directory))
    test_samples = load_dataset(test_directory)
 
    results = []
    for sample in test_samples:
        x = sample['vector']
        if x.shape[0] != weights.shape[1]:
            raise ValueError(
                f"Rozmiar obrazu testowego ({sample['filename']}) różni się od rozmiaru "
                f"wzorców treningowych: {x.shape[0]} vs {weights.shape[1]} pikseli.")
 
        outputs = weights @ x                      # iloczyny skalarne wszystkich neuronów
        winner = int(np.argmax(outputs))           # neuron zwycięski
        results.append((sample['label'], train_labels[winner], float(outputs[winner])))
    return results
 
 
def main(argv):
    if len(argv) < 3:
        print("Użycie: madaline_ocr.py train_directory test_directory")
        return 1
    try:
        results = recognize(argv[1], argv[2])
    except (FileNotFoundError, ValueError) as exc:
        print(f"Błąd: {exc}", file=sys.stderr)
        return 1
 
    for test_label, winner_label, confidence in results:
        print(f"{test_label} -> {winner_label}, confidence: {confidence:.3f}")
    return 0
 
 
if __name__ == "__main__":
    sys.exit(main(sys.argv))