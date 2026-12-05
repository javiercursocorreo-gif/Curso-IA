#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera EJERCICIOS_MANEJO_FICHEROS_PROMPTS.pdf (1 página Letter, formato senior +65)
con 6 ejercicios encadenados de manejo de ficheros mediante prompts en Antigravity.
Sin dependencias externas (Python estándar puro).
"""
import os

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
CURSO_IA_DIR = os.path.dirname(SCRIPTS_DIR)
DEST_DIR = os.path.join(CURSO_IA_DIR, "CLASES", "7. MAPA_GESTION_PROYECTO_CON_IA")
PDF_PATH = os.path.join(DEST_DIR, "EJERCICIOS_MANEJO_FICHEROS_PROMPTS.pdf")


def esc(text):
    text = str(text)
    text = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    repl = {
        "á": "\xe1", "é": "\xe9", "í": "\xed", "ó": "\xf3", "ú": "\xfa",
        "Á": "\xc1", "É": "\xc9", "Í": "\xcd", "Ó": "\xd3", "Ú": "\xda",
        "ñ": "\xf1", "Ñ": "\xd1", "ü": "\xfc", "Ü": "\xdc",
        "«": "<<", "»": ">>", "•": "-", "—": "-", "–": "-",
        "º": "o", "ª": "a", "¿": "\xbf", "¡": "\xa1",
        "➔": "->", "→": "->", "’": "'", "‘": "'", "“": '"', "”": '"',
    }
    for k, v in repl.items():
        text = text.replace(k, v)
    return text


def wrap_lines(text, max_chars):
    out = []
    for para in str(text).split("\n"):
        para = para.strip()
        if not para:
            continue
        cur, cur_len = [], 0
        for w in para.split(" "):
            if not w:
                continue
            add = len(w) + (1 if cur else 0)
            if cur_len + add > max_chars and cur:
                out.append(" ".join(cur))
                cur = [w]
                cur_len = len(w)
            else:
                cur.append(w)
                cur_len += add
        if cur:
            out.append(" ".join(cur))
    return out


EXERCISES = [
    (
        "1. CREAR UN DOCUMENTO PDF CON UN TEXTO CONCRETO",
        'Dentro de mis_proyectos/, creame un documento PDF llamado receta_tortilla.pdf con este contenido exacto: Ingredientes: 4 huevos, 3 patatas, 1 cebolla, aceite de oliva y sal.',
    ),
    (
        "2. MODIFICAR EL PDF SIN BORRAR LO ANTERIOR",
        'Abre mis_proyectos/receta_tortilla.pdf y anade al final una linea nueva que ponga: Truco: dejar reposar la patata con el huevo 10 minutos antes de cuajar.',
    ),
    (
        "3. CREAR OTRO PDF PARECIDO BASADO EN EL PRIMERO",
        'Basandote en el formato de mis_proyectos/receta_tortilla.pdf, creame otro documento PDF llamado receta_gazpacho.pdf con los ingredientes y el truco para hacer gazpacho andaluz.',
    ),
    (
        "4. BORRAR UNO DE LOS DOS PDFs",
        'Borra el archivo mis_proyectos/receta_gazpacho.pdf porque al final no lo voy a preparar hoy.',
    ),
    (
        "5. CREAR OTRO PDF Y RENOMBRARLOS NUMERANDOLOS",
        'Crea otro PDF llamado lista_compra.pdf dentro de mis_proyectos/ con 4 productos de supermercado, y despues renombra los dos PDFs que quedan numerandolos por delante: 01_ y 02_.',
    ),
    (
        "6. COMPROBACION FINAL DE LA CARPETA",
        'Dime exactamente que documentos PDF hay ahora dentro de mis_proyectos/ y que contiene cada uno.',
    ),
]


def build_pdf():
    W, H = 612, 792
    M = 40
    cmds = []

    # Cabecera
    cmds.append("0.06 0.14 0.30 rg")
    cmds.append(f"{M} {H - 86} {W - 2*M} 54 re f")
    cmds.append("1 1 1 rg")
    cmds.append("BT /F2 15 Tf")
    cmds.append(f"{M + 16} {H - 54} Td ({esc('TALLER PRACTICO: MANEJO DE FICHEROS CON PROMPTS')}) Tj ET")
    cmds.append("0.75 0.88 1.0 rg")
    cmds.append("BT /F1 9.5 Tf")
    cmds.append(f"{M + 16} {H - 72} Td ({esc('6 ejercicios encadenados paso a paso dentro de la carpeta mis_proyectos/ (Antigravity IDE)')}) Tj ET")

    # Nota inicial
    y = H - 104
    cmds.append("0.93 0.97 1.0 rg")
    cmds.append(f"{M} {y - 44} {W - 2*M} 44 re f")
    cmds.append("0.15 0.45 0.80 RG 1 w")
    cmds.append(f"{M} {y - 44} {W - 2*M} 44 re S")
    cmds.append("0.08 0.16 0.28 rg BT /F1 8.8 Tf")
    cmds.append(f"{M + 10} {y - 13} Td ({esc('1) Abre tu carpeta raiz en Antigravity (File > Open Folder) y copia estos 6 prompts en orden.')}) Tj ET")
    cmds.append("BT /F1 8.8 Tf")
    cmds.append(f"{M + 10} {y - 25} Td ({esc('2) Modo silencioso: la IA crea, cambia y renombra tus PDFs directamente sin pedir confirmaciones.')}) Tj ET")
    cmds.append("BT /F1 8.8 Tf")
    cmds.append(f"{M + 10} {y - 37} Td ({esc('3) Aqui NO hace falta abrir la Terminal (solo te dara un comando si algun dia subes a GitHub o abres un servidor).')}) Tj ET")

    y -= 58
    for title, prompt in EXERCISES:
        lines = wrap_lines("Prompt: " + prompt, 86)
        box_h = 24 + len(lines) * 13 + 8
        cmds.append("0.98 0.99 1.0 rg")
        cmds.append(f"{M} {y - box_h} {W - 2*M} {box_h} re f")
        cmds.append("0.78 0.84 0.92 RG 0.8 w")
        cmds.append(f"{M} {y - box_h} {W - 2*M} {box_h} re S")

        # Barra lateral azul
        cmds.append("0.12 0.45 0.82 rg")
        cmds.append(f"{M} {y - box_h} 5 {box_h} re f")

        # Titulo del ejercicio
        cmds.append("0.06 0.20 0.44 rg BT /F2 10.5 Tf")
        cmds.append(f"{M + 14} {y - 17} Td ({esc(title)}) Tj ET")

        # Texto del prompt
        py = y - 33
        cmds.append("0.12 0.16 0.22 rg")
        for line in lines:
            cmds.append("BT /F1 9.5 Tf")
            cmds.append(f"{M + 14} {py} Td ({esc(line)}) Tj ET")
            py -= 13

        y -= (box_h + 9)

    # Pie
    cmds.append("0.42 0.48 0.56 rg BT /F1 8.5 Tf")
    cmds.append(f"{M} 24 Td ({esc('CURSO DE INTELIGENCIA ARTIFICIAL (+65) - Practica guiada en mis_proyectos/ (segura para el Core)')}) Tj ET")

    stream = "\n".join(cmds).encode("latin-1", "replace")
    objs = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        f"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>\nendobj\n".encode("latin-1"),
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n",
        b"5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n",
        f"6 0 obj\n<< /Length {len(stream)} >>\nstream\n".encode("latin-1") + stream + b"\nendstream\nendobj\n",
    ]

    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objs:
        offsets.append(len(out))
        out.extend(obj)
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("latin-1"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
    out.extend(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("latin-1"))

    with open(PDF_PATH, "wb") as f:
        f.write(out)
    print(f"✅ PDF generado: {PDF_PATH}")


if __name__ == "__main__":
    build_pdf()
