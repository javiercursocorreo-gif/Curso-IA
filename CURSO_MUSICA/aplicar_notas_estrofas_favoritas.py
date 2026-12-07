#!/usr/bin/env python3
"""Añade las primeras 2 notas de melodía (Mano Derecha) en cada título de estrofa de las canciones favoritas."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

REPLACEMENTS = {
    "CANCION_01_TO_ALL_THE_GIRLS.html": [
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 1]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 1] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 2]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 2] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO FINAL · CLÍMAX]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO FINAL · CLÍMAX] (🎵 M.D.: Mi · Sol)</span>'),
    ],
    "CANCION_02_HALLELUJAH.html": [
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 1]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Sol · La)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 1]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 1] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 2]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 2] (🎵 M.D.: Sol · La)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 2]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 2] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 3]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 3] (🎵 M.D.: Sol · La)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 3]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 3] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 4]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 4] (🎵 M.D.: Sol · La)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 4]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 4] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 5 & FINAL]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 5 & FINAL] (🎵 M.D.: Sol · La)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO FINAL · CLÍMAX]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO FINAL · CLÍMAX] (🎵 M.D.: Mi · Sol)</span>'),
    ],
    "CANCION_04_CUANDO_CALIENTA_EL_SOL.html": [
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 1]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Fa · Mi)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 2]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 2] (🎵 M.D.: Fa · Mi)</span>'),
    ],
    "CANCION_05_CON_TE_PARTIRO.html": [
        ('[Estrofa 1]', '<span class="chord" style="color:#fbbf24;">[Estrofa 1] (🎵 M.D.: La · Si)</span>'),
        ('[Estribillo]', '<span class="chord" style="color:#fbbf24;">[Estribillo] (🎵 M.D.: Sol · La)</span>'),
    ],
    "CANCION_09_AMOR_AMOR_AMOR.html": [
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 1]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Sol · Do)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[PUENTE MODULANTE · ÍNTIMO]</span>',
         '<span class="chord" style="color:#fbbf24;">[PUENTE MODULANTE · ÍNTIMO] (🎵 M.D.: La · Si)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTROFA 2 · REEXPOSICIÓN]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTROFA 2 · REEXPOSICIÓN] (🎵 M.D.: Sol · Do)</span>'),
    ],
    "CANCION_19_PERFIDIA.html": [
        ('<span class="chord" style="color:#fb7185;">[INTRODUCCIÓN - EN LA MENOR]</span>',
         '<span class="chord" style="color:#fb7185;">[INTRODUCCIÓN - EN LA MENOR] (🎵 M.D.: Mi · La)</span>'),
        ('<span class="chord" style="color:#c084fc;">[PUENTE MODULANTE]</span>',
         '<span class="chord" style="color:#c084fc;">[PUENTE MODULANTE] (🎵 M.D.: Sol · Do)</span>'),
    ],
    "CANCION_21_AMAPOLA.html": [
        ('<span class="chord" style="color:#fb7185;">[ESTROFA 1 - EN LA MENOR (Am)]</span>',
         '<span class="chord" style="color:#fb7185;">[ESTROFA 1 - EN LA MENOR (Am)] (🎵 M.D.: Mi · La)</span>'),
        ('<span class="chord" style="color:#fbbf24;">[ESTRIBILLO - MODULACIÓN A DO MAYOR (C)]</span>',
         '<span class="chord" style="color:#fbbf24;">[ESTRIBILLO - MODULACIÓN A DO MAYOR (C)] (🎵 M.D.: Sol · Do)</span>'),
    ],
    "CANCION_25_CANT_HELP_FALLING_IN_LOVE.html": [
        ('<span class="chord">[PARTE 1]</span>',
         '<span class="chord">[PARTE 1] (🎵 M.D.: Do · Sol)</span>'),
        ('<span class="chord">[PUENTE]</span>',
         '<span class="chord">[PUENTE] (🎵 M.D.: Si · Mi)</span>'),
    ],
    "CANCION_26_UNCHAINED_MELODY.html": [
        ('<span class="chord">[ESTRIBILLO 1]</span>',
         '<span class="chord">[ESTRIBILLO 1] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord">[PUENTE CLÍMAX]</span>',
         '<span class="chord">[PUENTE CLÍMAX] (🎵 M.D.: Sol · La)</span>'),
    ],
    "CANCION_29_BORN_FREE.html": [
        ('<span class="chord">[INTRO]</span>',
         '<span class="chord">[INTRO] (🎵 M.D.: Do · Sol)</span>'),
        ('<span class="chord">[ESTRIBILLO / CLÍMAX]</span>',
         '<span class="chord">[ESTRIBILLO / CLÍMAX] (🎵 M.D.: Mi · Sol)</span>'),
    ],
    "CANCION_34_WHAT_A_WONDERFUL_WORLD.html": [
        ('<span class="chord" style="color:#fbbf24;">[INTRO INSTRUMENTAL] (2 compases antes de empezar a cantar)</span>',
         '<span class="chord" style="color:#fbbf24;">[INTRO INSTRUMENTAL] (Mano Derecha: Re - Do)</span>'),
    ],
    "CANCION_36_O_SOLE_MIO.html": [
        ('[Estrofa 1]', '<span class="chord" style="color:#fbbf24;">[Estrofa 1] (🎵 M.D.: Sol · Mi)</span>'),
        ('[Estribillo]', '<span class="chord" style="color:#fbbf24;">[Estribillo] (🎵 M.D.: Do · Si)</span>'),
    ],
    "CANCION_37_PARLAMI_DAMORE_MARIU.html": [
        ('[Estrofa 1]', '<span class="chord" style="color:#fbbf24;">[Estrofa 1] (🎵 M.D.: Re · Sib)</span>'),
        ('[Estribillo Inmortal]', '<span class="chord" style="color:#fbbf24;">[Estribillo Inmortal] (🎵 M.D.: Mi · La)</span>'),
    ],
    "CANCION_38_YOULL_BE_IN_MY_HEART.html": [
        ('<span class="chord">[ESTROFA 1]</span>',
         '<span class="chord">[ESTROFA 1] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord">[ESTROFA 2]</span>',
         '<span class="chord">[ESTROFA 2] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord">[ESTRIBILLO - CORO PRINCIPAL]</span>',
         '<span class="chord">[ESTRIBILLO - CORO PRINCIPAL] (🎵 M.D.: Do · Re)</span>'),
        ('<span class="chord">[ESTROFA 3]</span>',
         '<span class="chord">[ESTROFA 3] (🎵 M.D.: Mi · Sol)</span>'),
        ('<span class="chord">[ESTRIBILLO - CORO]</span>',
         '<span class="chord">[ESTRIBILLO - CORO] (🎵 M.D.: Do · Re)</span>'),
        ('<span class="chord">[PUENTE - CRESCENDO EMOCIONAL]</span>',
         '<span class="chord">[PUENTE - CRESCENDO EMOCIONAL] (🎵 M.D.: La · Si)</span>'),
        ('<span class="chord">[ESTRIBILLO FINAL - CLÍMAX ORQUESTAL]</span>',
         '<span class="chord">[ESTRIBILLO FINAL - CLÍMAX ORQUESTAL] (🎵 M.D.: Do · Re)</span>'),
    ],
}


def main():
    updated = 0
    for fname, pairs in REPLACEMENTS.items():
        path = os.path.join(BASE_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        changed = False
        for old, new in pairs:
            if new not in txt and old in txt:
                txt = txt.replace(old, new)
                changed = True
        if changed:
            with open(path, "w", encoding="utf-8") as f:
                f.write(txt)
            updated += 1
            print(f"[OK] {fname}")
        else:
            print(f"[SKIP] {fname} (ya actualizado o sin coincidencias)")
    print(f"Total canciones actualizadas: {updated}/{len(REPLACEMENTS)}")


if __name__ == "__main__":
    main()
