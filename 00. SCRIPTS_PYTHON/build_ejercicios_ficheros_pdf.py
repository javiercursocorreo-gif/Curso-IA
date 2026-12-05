#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera EJERCICIOS_MANEJO_FICHEROS_PROMPTS.pdf (2 páginas Letter, letra cómoda +65)
con 8 ejercicios encadenados de manejo de ficheros y carpetas mediante prompts en Antigravity.
Sin dependencias externas (Python estándar puro) y con escritura atómica segura.
"""
import os
import shutil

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
        "º": "\xb0", "ª": "\xaa", "¿": "\xbf", "¡": "\xa1",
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
        "1. CREAR UN DOCUMENTO PDF CON UNA RECETA COMPLETA",
        "Dentro de mi carpeta de proyectos, créame un documento PDF llamado receta_tortilla.pdf con la receta de la tortilla de patatas (título, ingredientes y pasos).",
    ),
    (
        "2. MODIFICAR EL PDF SIN BORRAR LO ANTERIOR",
        "En el documento receta_tortilla.pdf añade al final una línea nueva que ponga: Truco: dejar reposar la patata con el huevo 10 minutos antes de cuajar.",
    ),
    (
        "3. CREAR OTRO PDF PARECIDO BASADO EN EL PRIMERO",
        "Basándote en el formato de receta_tortilla.pdf, créame otro documento PDF llamado receta_gazpacho.pdf con la receta del gazpacho andaluz.",
    ),
    (
        "4. BORRAR UNO DE LOS DOS PDFs",
        "Borra el documento receta_gazpacho.pdf porque al final no lo voy a preparar hoy.",
    ),
    (
        "5. CREAR OTRO PDF Y RENOMBRARLOS NUMERÁNDOLOS",
        "Crea otro PDF llamado lista_compra.pdf con 4 productos de supermercado, y después renombra los dos PDFs que quedan numerándolos por delante: 01_ y 02_.",
    ),
    (
        "6. CREAR UNA CARPETA Y ORDENAR TUS ARCHIVOS DENTRO",
        "Crea una carpeta llamada COCINA dentro de MIS_PROYECTOS y mueve allí dentro los dos PDFs (01_receta_tortilla.pdf y 02_lista_compra.pdf).",
    ),
    (
        "7. COMPROBACIÓN FINAL DE TUS DOCUMENTOS",
        "Dime exactamente qué carpetas y documentos PDF tengo ahora en mi carpeta de proyectos y resúmeme qué contiene cada uno.",
    ),
    (
        "8. DEMO: CREAR UNA PORTADA WEB BONITA Y VERLA EN EL NAVEGADOR",
        "Créame una página web bonita (index.html) con tarjetas grandes para abrir mis PDFs y prepárame el comando para verla en el navegador. [Te dará un bloque para copiar en Terminal > New Terminal].",
    ),
]


def draw_exercise_card(cmds, y, title, prompt, W, M):
    lines = wrap_lines("Prompt: " + prompt, 78)
    box_h = 28 + len(lines) * 14.5 + 10
    cmds.append("0.98 0.99 1.0 rg")
    cmds.append(f"{M} {y - box_h} {W - 2*M} {box_h} re f")
    cmds.append("0.78 0.84 0.92 RG 0.8 w")
    cmds.append(f"{M} {y - box_h} {W - 2*M} {box_h} re S")

    if title.startswith("8."):
        cmds.append("0.08 0.62 0.42 rg")
    else:
        cmds.append("0.12 0.45 0.82 rg")
    cmds.append(f"{M} {y - box_h} 6 {box_h} re f")

    if title.startswith("8."):
        cmds.append("0.04 0.42 0.28 rg BT /F2 11 Tf")
    else:
        cmds.append("0.06 0.20 0.44 rg BT /F2 11 Tf")
    cmds.append(f"{M + 16} {y - 20} Td ({esc(title)}) Tj ET")

    py = y - 38
    cmds.append("0.12 0.16 0.22 rg")
    for line in lines:
        cmds.append("BT /F1 10.2 Tf")
        cmds.append(f"{M + 16} {py} Td ({esc(line)}) Tj ET")
        py -= 14.5

    return y - (box_h + 14)


def build_pdf():
    W, H, M = 612, 792, 40

    # Página 1 (Cabecera + Nota + Ejercicios 1..4)
    c1 = []
    c1.append("0.06 0.14 0.30 rg")
    c1.append(f"{M} {H - 90} {W - 2*M} 58 re f")
    c1.append("1 1 1 rg BT /F2 15.5 Tf")
    c1.append(f"{M + 16} {H - 56} Td ({esc('TALLER PRÁCTICO: MANEJO DE FICHEROS CON PROMPTS')}) Tj ET")
    c1.append("0.75 0.88 1.0 rg BT /F1 9.8 Tf")
    c1.append(f"{M + 16} {H - 76} Td ({esc('8 ejercicios paso a paso: crear, editar, borrar, renombrar, ordenar en carpetas y web local')}) Tj ET")

    y = H - 106
    c1.append("0.93 0.97 1.0 rg")
    c1.append(f"{M} {y - 54} {W - 2*M} 54 re f")
    c1.append("0.15 0.45 0.80 RG 1 w")
    c1.append(f"{M} {y - 54} {W - 2*M} 54 re S")
    c1.append("0.08 0.16 0.28 rg BT /F1 9.2 Tf")
    c1.append(f"{M + 12} {y - 15} Td ({esc('1) En Antigravity (File > Open Folder) abre la carpeta MI_ESPACIO_ANTIGRAVITY (no solo MIS_PROYECTOS).')}) Tj ET")
    c1.append("BT /F1 9.2 Tf")
    c1.append(f"{M + 12} {y - 30} Td ({esc('2) Modo silencioso: en los pasos 1 al 7 la IA trabaja sin pedirte permisos ni sacar comandos de Terminal.')}) Tj ET")
    c1.append("BT /F1 9.2 Tf")
    c1.append(f"{M + 12} {y - 45} Td ({esc('3) El paso 8 te enseña cuándo sí te entrega un comando preparado para copiar en la Terminal.')}) Tj ET")

    y -= 70
    for title, prompt in EXERCISES[:4]:
        y = draw_exercise_card(c1, y, title, prompt, W, M)

    c1.append("0.42 0.48 0.56 rg BT /F1 8.8 Tf")
    c1.append(f"{M} 26 Td ({esc('CURSO DE INTELIGENCIA ARTIFICIAL (+65) - Página 1 de 2 (Continúa en la página siguiente)')}) Tj ET")

    # Página 2 (Ejercicios 5..8)
    c2 = []
    c2.append("0.06 0.14 0.30 rg")
    c2.append(f"{M} {H - 68} {W - 2*M} 36 re f")
    c2.append("1 1 1 rg BT /F2 13 Tf")
    c2.append(f"{M + 16} {H - 54} Td ({esc('TALLER PRÁCTICO (CONT.) - ORDENAR CARPETAS, RESUMEN Y WEB LOCAL')}) Tj ET")

    y2 = H - 88
    for title, prompt in EXERCISES[4:]:
        y2 = draw_exercise_card(c2, y2, title, prompt, W, M)

    c2.append("0.42 0.48 0.56 rg BT /F1 8.8 Tf")
    c2.append(f"{M} 26 Td ({esc('CURSO DE INTELIGENCIA ARTIFICIAL (+65) - Página 2 de 2 - Práctica segura en MIS_PROYECTOS/')}) Tj ET")

    s1 = "\n".join(c1).encode("latin-1", "replace")
    s2 = "\n".join(c2).encode("latin-1", "replace")

    objs = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 >>\nendobj\n",
        f"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> /Contents 7 0 R >>\nendobj\n".encode("latin-1"),
        f"4 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> /Contents 8 0 R >>\nendobj\n".encode("latin-1"),
        b"5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n",
        b"6 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n",
        f"7 0 obj\n<< /Length {len(s1)} >>\nstream\n".encode("latin-1") + s1 + b"\nendstream\nendobj\n",
        f"8 0 obj\n<< /Length {len(s2)} >>\nstream\n".encode("latin-1") + s2 + b"\nendstream\nendobj\n",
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

    tmp_path = PDF_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(out)
    if os.path.getsize(tmp_path) <= 0:
        raise RuntimeError("PDF generado vacío")
    shutil.move(tmp_path, PDF_PATH)
    print(f"✅ PDF generado ({os.path.getsize(PDF_PATH)} bytes, 2 págs): {PDF_PATH}")


if __name__ == "__main__":
    build_pdf()
