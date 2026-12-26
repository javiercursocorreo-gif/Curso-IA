#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_taller_lyria_4.py
Genera 'TALLER_PROGRESIVO_LYRIA_4_FLOW_MUSIC.pdf' (2 págs. A4, Python estándar nativo)
Ejercicio práctico progresivo en 6 pasos aplicando todas las funciones reales de
Google Lyria 4 dentro de Google AI Studio (aistudio.google.com -> Audio -> Lyria 4).
"""

import os
import textwrap

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_OUT = os.path.join(OUT_DIR, "TALLER_PROGRESIVO_LYRIA_4_FLOW_MUSIC.pdf")

PURPLE = (0.576, 0.200, 0.918)       # #9333EA
PURPLE_SOFT = (0.980, 0.961, 1.000)  # #FAF5FF
PURPLE_BDR = (0.847, 0.706, 0.996)   # #D8B4FE
BLUE = (0.008, 0.518, 0.780)         # #0284C7
BLUE_SOFT = (0.941, 0.976, 1.000)    # #F0F9FF
BLUE_BDR = (0.490, 0.827, 0.988)     # #7DD3FC
GREEN = (0.086, 0.502, 0.239)        # #15803D
GREEN_SOFT = (0.941, 0.992, 0.957)   # #F0FDF4
GREEN_BDR = (0.525, 0.937, 0.675)    # #86EFAC
AMBER = (0.706, 0.325, 0.035)        # #B45309
AMBER_SOFT = (1.000, 0.984, 0.922)   # #FFFBEB
AMBER_BDR = (0.988, 0.827, 0.302)    # #FCD34D
RED = (0.725, 0.110, 0.110)          # #B91C1C
RED_SOFT = (0.996, 0.949, 0.949)     # #FEF2F2
RED_BDR = (0.988, 0.647, 0.647)      # #FCA5A5
DARK = (0.059, 0.090, 0.165)         # #0F172A
TEXT = (0.118, 0.161, 0.231)         # #1E293B
MUTED = (0.392, 0.455, 0.545)        # #64748B
CARD_BG = (0.973, 0.980, 0.988)      # #F8FAFC
CARD_BDR = (0.886, 0.910, 0.941)     # #E2E8F0
WHITE = (1.0, 1.0, 1.0)


def pdf_escape(text: str) -> str:
    replacements = {
        "\u2014": "-", "\u2013": "-", "\u2018": "'", "\u2019": "'",
        "\u201c": "<<", "\u201d": ">>", "\u00ab": "<<", "\u00bb": ">>",
        "\u2022": "\x95", "\u2026": "...", "\u2192": "->", "\u20ac": "\x80",
        "\u00b0": "\xb0", "\u00ba": "\xba", "\u00aa": "\xaa",
        "\u00bf": "\xbf", "\u00a1": "\xa1",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    out = text.encode("cp1252", errors="replace").decode("latin-1")
    return out.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class NativePDF:
    def __init__(self, w=595.28, h=841.89):
        self.w = w
        self.h = h
        self.pages = []
        self.buf = []

    def new_page(self): self.buf = []
    def end_page(self): self.pages.append("".join(self.buf)); self.buf = []
    def fill_rgb(self, rgb): self.buf.append(f"{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} rg\n")
    def stroke_rgb(self, rgb): self.buf.append(f"{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} RG\n")
    def lw(self, v): self.buf.append(f"{v:.2f} w\n")

    def rect(self, x, y, w, h, fill=True, stroke=True):
        op = "B" if (fill and stroke) else ("f" if fill else "S")
        self.buf.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {op}\n")

    def line(self, x1, y1, x2, y2):
        self.buf.append(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S\n")

    def text(self, x, y, txt, size=9, font="F1", color=TEXT):
        self.fill_rgb(color)
        self.buf.append(f"BT /{font} {size:.2f} Tf {x:.2f} {y:.2f} Td ({pdf_escape(txt)}) Tj ET\n")

    def wrap_lines(self, txt, max_w, size, is_bold=False):
        factor = 0.54 if is_bold else 0.50
        max_chars = max(18, int(max_w / (size * factor)))
        return textwrap.wrap(txt, width=max_chars, break_long_words=False, break_on_hyphens=False) or [""]

    def header(self, kicker, page_num, total_pages, title, subtitle, accent=PURPLE):
        self.fill_rgb(DARK)
        self.rect(0, self.h - 74, self.w, 74, fill=True, stroke=False)
        self.fill_rgb(accent)
        self.rect(0, self.h - 78, self.w, 4, fill=True, stroke=False)
        self.text(36, self.h - 24, kicker, 7.8, "F2", (0.88, 0.90, 0.94))
        self.text(self.w - 92, self.h - 24, f"PÁG. {page_num} DE {total_pages}", 7.8, "F2", (0.91, 0.84, 0.99))
        self.text(36, self.h - 46, title, 14.6, "F2", WHITE)
        self.text(36, self.h - 62, subtitle, 8.5, "F1", (0.82, 0.86, 0.92))

    def footer(self, note):
        self.stroke_rgb(CARD_BDR)
        self.lw(0.6)
        self.line(36, 34, self.w - 36, 34)
        self.text(36, 22, note, 7.0, "F1", MUTED)

    def draw_card(self, x, y_top, w, title, items, accent=PURPLE, bg=CARD_BG, border=CARD_BDR,
                  title_size=9.7, body_size=8.3, lead_h=11.4, pad=9.5, alert_style=False, bullet=True):
        inner_w = w - 2 * pad - 6
        rendered = []
        total_lines = 0
        for lead, body in items:
            if bullet:
                full = f"• {lead}: {body}" if lead else f"• {body}"
            else:
                full = f"{lead}: {body}" if lead else body
            lines = self.wrap_lines(full, inner_w, body_size)
            rendered.append((lead, body, lines))
            total_lines += len(lines)

        box_h = pad + 15 + total_lines * lead_h + max(0, len(items) - 1) * 2.8 + pad - 2
        y_bot = y_top - box_h

        self.fill_rgb(bg)
        self.stroke_rgb(border)
        self.lw(1.0 if alert_style else 0.8)
        self.rect(x, y_bot, w, box_h, fill=True, stroke=True)
        self.fill_rgb(accent)
        self.rect(x, y_bot, 4, box_h, fill=True, stroke=False)

        self.text(x + pad + 4, y_top - pad - 8, title, title_size, "F2", accent if alert_style else DARK)
        self.stroke_rgb(border)
        self.lw(0.5)
        self.line(x + pad + 4, y_top - pad - 13, x + w - pad, y_top - pad - 13)

        cy = y_top - pad - 25
        for lead, body, lines in rendered:
            for i, ln in enumerate(lines):
                target = (f"• {lead}:" if bullet else f"{lead}:") if lead else ""
                if i == 0 and lead and ln.startswith(target):
                    rest = ln[len(target):]
                    self.text(x + pad + 4, cy, target, body_size, "F2", RED if alert_style else DARK)
                    pw = len(target) * body_size * 0.50
                    self.text(x + pad + 4 + pw + 1.5, cy, rest, body_size, "F1", TEXT)
                else:
                    self.text(x + pad + 4, cy, ln, body_size, "F1", TEXT)
                cy -= lead_h
            cy -= 2.8
        return y_bot

    def save(self, path):
        objs = [b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"]
        n = len(self.pages)
        kids = " ".join(f"{5 + 2 * i} 0 R" for i in range(n))
        objs.append(f"2 0 obj\n<< /Type /Pages /Kids [{kids}] /Count {n} >>\nendobj\n".encode("latin-1"))
        objs.append(b"3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n")
        objs.append(b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n")
        for i, s in enumerate(self.pages):
            pid, cid = 5 + 2 * i, 6 + 2 * i
            d = s.encode("latin-1")
            objs.append(
                f"{pid} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.w:.2f} {self.h:.2f}] "
                f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {cid} 0 R >>\nendobj\n".encode("latin-1")
            )
            objs.append(f"{cid} 0 obj\n<< /Length {len(d)} >>\nstream\n".encode("latin-1") + d + b"\nendstream\nendobj\n")
        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offs = [0]
        for o in objs:
            offs.append(len(out))
            out.extend(o)
        xr = len(out)
        out.extend(f"xref\n0 {len(objs) + 1}\n".encode("latin-1"))
        out.extend(b"0000000000 65535 f \n")
        for off in offs[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
        out.extend(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xr}\n%%EOF\n".encode("latin-1"))
        with open(path, "wb") as f:
            f.write(out)


def build():
    pdf = NativePDF()
    M = 36
    W = pdf.w - 2 * M
    FOOT = "ECOSISTEMA GOOGLE IA · MAPA 3: GOOGLE FLOW · TALLER PROGRESIVO LYRIA 4 (AI STUDIO / FLOW) · 26/12/2026"

    # PÁGINA 1: REGLAS REALES + ESCALERA PASOS 1 A 4
    pdf.new_page()
    pdf.header(
        "ECOSISTEMA GOOGLE IA  |  MAPA 3: GOOGLE FLOW  |  EJERCICIO PRÁCTICO LYRIA 4",
        1, 2,
        "Taller Progresivo: Del Silbido a la Ópera Sinfónica",
        "Escalera validada en España en Google AI Studio -> Audio -> Lyria 4 (sin empezar de cero)",
        accent=PURPLE
    )

    y = pdf.h - 92
    y = pdf.draw_card(
        M, y, W,
        "4 Reglas Reales Validadas en España (Léelo antes de empezar)",
        [
            ("1. Dónde entrar", "Entra en Google AI Studio (aistudio.google.com) -> Audio -> Lyria 4. (En Flow Music algunas funciones de audio aún muestran 'no disponible en tu región')."),
            ("2. Solo SILBIDO (sin voz)", "Graba un SILBIDO limpio de 6-10 s (o sube un MP3 instrumental de piano/guitarra sin pista de voz). El filtro bloquea cualquier audio detectado como voz humana."),
            ("3. Cero nombres de artistas", "NO escribas nombres de grupos ni cantantes reales (ej. Los Secretos, Eagles): el filtro los bloquea. Describe siempre época, estilo, emoción e instrumentos."),
            ("4. Cuota diaria (2-3/día)", "Incluso con cuenta Google AI Pro, AI Studio aplica un límite propio muy corto (~2-3 generaciones/día) antes de pedir créditos API. Ve directo a la prueba que más te interese (no gastes turnos intermedios)."),
        ],
        accent=RED, bg=RED_SOFT, border=RED_BDR, alert_style=True
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 1 · Sube tu silbido -> Canción acústica con voz",
        [
            ("Objetivo", "Comprobar que Lyria 4 reconoce tu silbido y construye tu canción base en 45 segundos."),
            ("Prompt 1", "<<Transforma este silbido en una balada acústica pop-rock melódica de finales de los años 70, con guitarras acústicas de doce cuerdas, bajo cálido, batería suave y voz emotiva en español. Duración: 45 segundos.>>"),
        ],
        accent=PURPLE, bg=PURPLE_SOFT, border=PURPLE_BDR, bullet=False
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 2 · Quita la voz (Solo pista instrumental / karaoke)",
        [
            ("Objetivo", "Probar la edición por turnos (stems): conservar la música exacta y eliminar la voz."),
            ("Prompt 2", "<<Mantén exactamente esta melodía y los mismos instrumentos, pero quita completamente la voz principal para dejar solo la versión instrumental.>>"),
        ],
        accent=BLUE, bg=BLUE_SOFT, border=BLUE_BDR, bullet=False
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 3 · Cambia de género (Jazz íntimo y luego Salsa)",
        [
            ("Turno A (Jazz)", "<<Mantén mi melodía, pero transforma el arreglo en un jazz cálido de club nocturno con contrabajo, piano suave y escobillas.>>"),
            ("Turno B (Salsa)", "<<Ahora conviértela en una salsa alegre y bailable con dos trompetas, saxo, trombón, piano montuno y percusión latina.>>"),
        ],
        accent=AMBER, bg=AMBER_SOFT, border=AMBER_BDR, bullet=False
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 4 · Banda sonora cinematográfica (Creciendo)",
        [
            ("Objetivo", "Dar el salto de banda pequeña a sonido grande de película (orquesta moderna)."),
            ("Prompt 4", "<<Conserva mi melodía principal y reimagínala como una banda sonora cinematográfica épica: empieza con un solo de violonchelo íntimo, entran cuerdas amplias y trompas francesas, y crece hasta un gran clímax con percusión sinfónica. Duración: 1 minuto.>>"),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR, bullet=False
    )

    pdf.footer(FOOT)
    pdf.end_page()

    # PÁGINA 2: PASOS 5 A 7 (GRANDILOCUENTE SINFÓNICO + ÓPERA) + LÍMITES
    pdf.new_page()
    pdf.header(
        "ECOSISTEMA GOOGLE IA  |  MAPA 3: GOOGLE FLOW  |  EJERCICIO PRÁCTICO LYRIA 4",
        2, 2,
        "Nivel Épico: Sinfónico, Ópera y Extras",
        "Cómo llevar tu silbido hasta una gran ópera sinfónica con coro completo",
        accent=PURPLE
    )

    y = pdf.h - 92
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 5 · Ópera épica sinfónica con soprano (en español)",
        [
            ("Objetivo", "El gran momento espectacular del vídeo: tu melodía convertida en aria de ópera grandilocuente."),
            ("Prompt 5", "<<Convierte esta misma melodía en una ópera épica y grandilocuente en español, con voz de soprano lírica potente, orquesta sinfónica completa (cuerdas, metales majestuosos, timbales y arpa) y reverberación de gran teatro de ópera. Duración: 1 minuto y 30 segundos.>>"),
            ("Si canta en inglés", "Si en estilos épicos se cambia al inglés, respóndele: <<Me ha encantado la orquesta, pero cántala estrictamente en español con una soprano lírica.>>"),
        ],
        accent=PURPLE, bg=PURPLE_SOFT, border=PURPLE_BDR, bullet=False
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 6 · Clímax monumental: Coro completo + Final de cine",
        [
            ("Objetivo", "Sumar un gran coro mixto y alargar la pieza para un final imponente tipo estreno en gran sala."),
            ("Prompt 6", "<<Mantén la orquesta y la soprano, y añade un gran coro mixto épico en los últimos 30 segundos. Haz que la música crezca en intensidad hasta un acorde final monumental y largo, con sonido de sala de conciertos real en estéreo.>>"),
        ],
        accent=BLUE, bg=BLUE_SOFT, border=BLUE_BDR, bullet=False
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "PRUEBA 7 · Produce tus MP3 propios",
        [
            ("Descarga cada prueba", "En la página del ejemplo real puedes escuchar y descargar el MP3 correspondiente de cada paso (Memorias-1.mp3, Memorias-2.mp3, Memorias-3.mp3, Memorias-4.mp3...)."),
            ("Tu propia música", "Con programas de composición como GarageBand (gratis en Mac/iPad) o Logic Pro puedes componer tu propia melodía, exportarla como MP3 instrumental (sin pista de voz) y subirla a Lyria 4 para producirla paso a paso con esta misma escalera."),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR, bullet=False
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "Truco de oro + Expectativas realistas",
        [
            ("Un cambio por turno", "Pide una sola mejora por mensaje (primero quita la voz, luego cambia a orquesta, luego añade coro). Así escuchas el salto real de cada paso."),
            ("Estilos regionales", "Aún flojea en bulería flamenca, cumbia y timba; brilla especialmente en acústico, jazz, cine y ópera sinfónica."),
            ("Texto limpio al copiar", "Usa siempre los prompts de la última versión del PDF o pídelos en pantalla sin nombres de grupos reales."),
        ],
        accent=AMBER, bg=AMBER_SOFT, border=AMBER_BDR
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "3 preguntas para comentar en clase al terminar",
        [
            ("1", "¿Qué salto te sorprendió más: quitar la voz, pasar a jazz/salsa o llegar a la ópera sinfónica?"),
            ("2", "¿Reconociste tu silbido original incluso debajo de toda la orquesta y el coro?"),
            ("3", "¿Para qué recuerdo o celebración usarías una versión sinfónica nacida de un silbido tuyo?"),
        ],
        accent=DARK, bg=CARD_BG, border=CARD_BDR, bullet=False
    )

    y -= 12
    pdf.text(M, y, "Vídeo de referencia analizado: Javier Amblar — «NUEVO, Google Lanza Lyria 4: Le SILBAS y Te Hace la Canción» (https://youtu.be/7h3lCPcZYFE)", 7.3, "F1", MUTED)

    pdf.footer(FOOT)
    pdf.end_page()

    pdf.save(PDF_OUT)
    print(f"OK: {PDF_OUT}")


if __name__ == "__main__":
    build()
