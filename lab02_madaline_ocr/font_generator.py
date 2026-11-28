import os
import sys
 
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
 
# Rozmiar czcionki jako ułamek wysokości obrazu (dla h = 128 daje ok. 105 pt)
FONT_SIZE_RATIO = 0.82
 
 
def generate_font_image(w, h, x, y, font_file, letter, noise_level,
                        output_directory, seed=None, center=False):
    if len(letter) != 1:
        raise ValueError(f"Parametr letter musi być pojedynczym znakiem, otrzymano: '{letter}'")
    if not 0 <= noise_level <= 100:
        raise ValueError(f"noise_level musi należeć do przedziału [0, 100], otrzymano: {noise_level}")
 
    os.makedirs(output_directory, exist_ok=True)
 
    # 1. Rysowanie czystej litery na białym tle (PIL)
    font_size = round(FONT_SIZE_RATIO * h)
    try:
        font = ImageFont.truetype(font_file, font_size)
    except OSError as exc:
        raise IOError(f"Nie można wczytać czcionki '{font_file}': {exc}") from exc
 
    pil_image = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(pil_image)
 
    if center:
        # Ramka otaczająca sam kształt litery (względem punktu zakotwiczenia tekstu);
        # przesuwamy tekst tak, aby środek tej ramki wypadł w środku obrazu.
        left, top, right, bottom = draw.textbbox((0, 0), letter, font=font)
        x = round((w - (right - left)) / 2 - left)
        y = round((h - (bottom - top)) / 2 - top)
 
    draw.text((x, y), letter, font=font, fill=(0, 0, 0))
 
    # PIL zwraca RGB -> konwersja do skali szarości
    cv_color_image = np.asarray(pil_image)
    cv_gray_image = cv2.cvtColor(cv_color_image, cv2.COLOR_RGB2GRAY)
 
    # 2. Binaryzacja (progowanie)
    _, cv_bin_image = cv2.threshold(cv_gray_image, 128, 255, cv2.THRESH_BINARY)
 
    # 3. Szum losowy: odwrócenie piksela (0 <-> 255) z prawdopodobieństwem noise_level%
    rng = np.random.default_rng(seed)
    mask = rng.random((h, w)) < noise_level / 100.0
    image_noise = np.where(mask, 255 - cv_bin_image, cv_bin_image).astype(np.uint8)
 
    # 4. Zapis obrazu PNG
    image_filename = f"{letter}.png"
    cv2.imwrite(os.path.join(output_directory, image_filename), image_noise)
 
    # 5. Dopisanie linii do description.txt (tryb 'a' - tworzy plik, jeśli nie istnieje)
    desc_line = f"{image_filename}:letter {letter}, noise level {noise_level}%\n"
    with open(os.path.join(output_directory, "description.txt"), 'a', encoding='utf-8') as f:
        f.write(desc_line)
 
 
def main(argv):
    center = '--center' in argv
    argv = [a for a in argv if a != '--center']
 
    if len(argv) < 9:
        print("Użycie: font_generator.py w h x y font_file letter noise_level "
              "output_directory [seed] [--center]")
        return 1
 
    try:
        w, h, x, y = (int(v) for v in argv[1:5])
        font_file = argv[5]
        letter = argv[6]
        noise_level = int(argv[7])
        output_directory = argv[8]
        seed = int(argv[9]) if len(argv) > 9 else None
        generate_font_image(w, h, x, y, font_file, letter, noise_level,
                            output_directory, seed, center)
    except (ValueError, IOError) as exc:
        print(f"Błąd: {exc}", file=sys.stderr)
        return 1
    return 0
 
 
if __name__ == "__main__":
    sys.exit(main(sys.argv))