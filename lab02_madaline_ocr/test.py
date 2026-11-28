import os
import re
import shutil
import subprocess
import sys
 
from font_generator import generate_font_image
from madaline_ocr import recognize
 
# ----------------------------- konfiguracja ---------------------------------
LETTERS = ['a', 'b', 'c', 'd', 'e']
NOISE_LEVELS = [10, 30, 50, 90]          # wymagane w zadaniu (+ 0% osobno)
TRIALS = 20                              # liczba powtórzeń (losowych realizacji szumu)
W, H, X, Y = 128, 128, 28, 10            # parametry obrazu jak w przykładzie z wykładu
 
FONT_CANDIDATES = {
    'Times':    ['times.ttf', 'C:/Windows/Fonts/times.ttf'],
    'Consolas': ['consolas.ttf', 'C:/Windows/Fonts/consola.ttf'],
}
 
WORK_DIR = 'experiments'
REPORT_FILE = 'Raport.txt'
# -----------------------------------------------------------------------------
 
 
def find_font(name):
    for path in FONT_CANDIDATES[name]:
        if os.path.exists(path):
            return path
    return None
 
 
def fresh_dir(path):
    """Tworzy pusty katalog (usuwa starą zawartość - tylko wewnątrz WORK_DIR)."""
    if os.path.exists(path):
        shutil.rmtree(path)
    os.makedirs(path)
    return path
 
 
def generate_set(font, noise, out_dir, seed_base, center=False):
    fresh_dir(out_dir)
    for i, letter in enumerate(LETTERS):
        generate_font_image(W, H, X, Y, font, letter, noise, out_dir,
                            seed=seed_base + i, center=center)
 
 
def letter_of(label):
    return re.match(r"letter (\S+?),", label).group(1)
 
 
def evaluate(train_dir, test_font, noise, center=False):
    """Zwraca (skuteczność [%], średnie confidence) po TRIALS powtórzeniach."""
    trials = 1 if noise == 0 else TRIALS     # dla 0% szumu wynik jest deterministyczny
    tmp = os.path.join(WORK_DIR, 'tmp_test')
    correct = total = 0
    conf_sum = 0.0
    for t in range(trials):
        generate_set(test_font, noise, tmp, seed_base=noise * 10000 + t * 100,
                     center=center)
        for test_label, win_label, conf in recognize(train_dir, tmp):
            total += 1
            correct += letter_of(test_label) == letter_of(win_label)
            conf_sum += conf
    return 100.0 * correct / total, conf_sum / total
 
 
def cli_ocr(train_dir, test_dir):
    """Uruchamia właściwy program madaline_ocr.py z linii poleceń (surowe wyjście)."""
    res = subprocess.run([sys.executable, 'madaline_ocr.py', train_dir, test_dir],
                         capture_output=True, text=True, check=True)
    return res.stdout.strip()
 
 
def table(rows):
    lines = [f"{'Szum':>6} | {'Skuteczność':>12} | {'Śr. confidence':>14}",
             '-' * 40]
    for noise, acc, conf in rows:
        lines.append(f"{noise:>5}% | {acc:>11.1f}% | {conf:>14.3f}")
    return '\n'.join(lines)
 
 
def main():
    font_times = find_font('Times')
    font_consolas = find_font('Consolas')
    if font_times is None:
        sys.exit("Nie znaleziono czcionki Times (times.ttf).")
 
    os.makedirs(WORK_DIR, exist_ok=True)
    report = ["=" * 60,
              "RAPORT Z ZADANIA PROJEKTOWEGO: SIEĆ MADALINE OCR",
              "=" * 60,
              f"Litery: {', '.join(LETTERS)} | obraz {W}x{H}, pozycja ({X},{Y}) | "
              f"powtórzeń na poziom szumu: {TRIALS}", ""]
 
    # --- wzorce treningowe: Times, 0% szumu ---------------------------------
    train_dir = os.path.join(WORK_DIR, 'training_patterns')
    print("Generowanie wzorców treningowych (Times, 0%)...")
    generate_set(font_times, 0, train_dir, seed_base=0)
 
    # --- CZĘŚĆ 1: poprawność (0% szumu, trening == test) ----------------------
    print("Test poprawności (trening = test)...")
    report.append("--- CZĘŚĆ 1: TEST POPRAWNOŚCI (zbiór testowy = zbiór treningowy, 0% szumu) ---")
    report.append("> madaline_ocr.py training_patterns training_patterns")
    report.append(cli_ocr(train_dir, train_dir))
    results = recognize(train_dir, train_dir)
    ok = all(letter_of(t) == letter_of(w) and abs(c - 1.0) < 1e-9 for t, w, c in results)
    report.append(f"Wynik testu poprawności: {'OK (wszystkie confidence = 1.000)' if ok else 'BŁĄD'}")
    report.append("")
 
    # --- CZĘŚĆ 2: skuteczność dla różnych poziomów szumu ----------------------
    report.append("--- CZĘŚĆ 2: SKUTECZNOŚĆ DLA RÓŻNYCH POZIOMÓW SZUMU (Times -> Times) ---")
    rows = []
    raw_blocks = []
    for noise in [0] + NOISE_LEVELS:
        print(f"Szum {noise}%: {1 if noise == 0 else TRIALS} powtórzeń...")
        acc, conf = evaluate(train_dir, font_times, noise)
        rows.append((noise, acc, conf))
 
        # pojedyncza próbka pokazowa, uruchomiona właściwym programem z CLI
        sample_dir = os.path.join(WORK_DIR, f'test_patterns_{noise}')
        generate_set(font_times, noise, sample_dir, seed_base=noise * 10000 + 99)
        raw_blocks.append(f"> madaline_ocr.py training_patterns test_patterns_{noise}\n"
                          + cli_ocr(train_dir, sample_dir))
    report.append(table(rows))
    report.append("")
    report.append("Przykładowe surowe wyjście programu (jedna realizacja szumu na poziom):")
    report.extend(f"\n{block}" for block in raw_blocks)
    report.append("")
 
    # --- CZĘŚĆ 3: inny krój czcionki (punkt 5, dla chętnych) ------------------
    report.append("--- CZĘŚĆ 3: TESTY DLA INNYCH KROJÓW CZCIONKI ---")
    if font_consolas is None:
        report.append("Pominięto: nie znaleziono czcionki Consolas.")
    else:
        pairs = [('Times', font_times, 'Consolas', font_consolas),
                 ('Consolas', font_consolas, 'Times', font_times)]
        for center in (False, True):
            mode = "z automatycznym centrowaniem liter" if center else "bez centrowania (stałe x, y)"
            suffix = '_centered' if center else ''
            for train_name, train_font, test_name, test_font in pairs:
                alt_train = os.path.join(WORK_DIR, f'training_{train_name.lower()}{suffix}')
                generate_set(train_font, 0, alt_train, seed_base=0, center=center)
                rows = []
                for noise in [0] + NOISE_LEVELS:
                    print(f"Trening {train_name}, test {test_name}, {mode}, szum {noise}%...")
                    acc, conf = evaluate(alt_train, test_font, noise, center=center)
                    rows.append((noise, acc, conf))
                report.append(f"\n[Trening: {train_name}, test: {test_name}, {mode}]")
                report.append(table(rows))
 
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report) + '\n')
    print(f"\nGotowe. Wyniki zapisano w: {REPORT_FILE}")
 
 
if __name__ == "__main__":
    main()