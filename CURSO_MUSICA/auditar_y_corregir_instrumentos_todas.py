#!/usr/bin/env python3
"""Audita y corrige el mapeo MIDI base-10 (MSB 33) de todos los Keyboard Sets en todas las canciones."""
import glob
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FIXES = [
    ('"015": {"lsb": 1, "pc": 6', '"015": {"lsb": 1, "pc": 4'),
    ('"018": {"lsb": 1, "pc": 9', '"018": {"lsb": 1, "pc": 7'),
    ('"037": {"lsb": 3, "pc": 12', '"037": {"lsb": 3, "pc": 6'),
    ('"038": {"lsb": 3, "pc": 13', '"038": {"lsb": 3, "pc": 7'),
    ('"114": {"lsb": 11, "pc": 5', '"114": {"lsb": 11, "pc": 3'),
    ('"118": {"lsb": 11, "pc": 9', '"118": {"lsb": 11, "pc": 7'),
]


def main():
    files = sorted(glob.glob(os.path.join(BASE_DIR, "CANCION_*.html")))
    fixed_count = 0
    for path in files:
        fname = os.path.basename(path)
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()

        orig = txt
        for old, new in FIXES:
            txt = txt.replace(old, new)

        # Corregir fallback de cargarKeyboardSet (base 10, no base 16)
        txt = re.sub(
            r"(else\s*\{\s*const num = parseInt\(codigo, 10\);\s*if \(!isNaN\(num\) && num > 0\) \{\s*bankLsb = Math\.floor\(\(num - 1\) / )16(\);\s*pc = \(num - 1\) % )16(;)",
            r"\g<1>10\g<2>10\g<3>",
            txt,
            flags=re.DOTALL,
        )

        # Verificar que cargarKeyboardSet existe y envía 0xBF
        has_kbd = "function cargarKeyboardSet" in txt
        has_bf = "0xBF" in txt
        if txt != orig:
            with open(path, "w", encoding="utf-8") as f:
                f.write(txt)
            fixed_count += 1
            print(f"[FIXED] {fname} (kbd={has_kbd}, ch16={has_bf})")
        else:
            print(f"[OK]    {fname} (kbd={has_kbd}, ch16={has_bf})")

    print(f"Total archivos corregidos: {fixed_count}/{len(files)}")


if __name__ == "__main__":
    main()
