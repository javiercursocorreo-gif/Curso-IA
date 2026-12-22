#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_caso_practico_barrido_110_toyota.py
Genera los 2 PDFs del Taller #10 de Talleres y Proyectos (Python estándar nativo, sin dependencias):
  1) CASO_PRACTICO_BARRIDO_110_VIDEOS_TOYOTA.pdf (2 págs. A4 — Proceso + Paso 0 buscar canal + Prompts)
  2) EJEMPLO_MANUAL_RAPIDO_TOYOTA_HIBRIDO.pdf (3 págs. A4 — Ejemplo real terminado genérico Toyota)
CERO menciones a modelos concretos privados del profesor.
"""

import os
import textwrap

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_CASO = os.path.join(OUT_DIR, "CASO_PRACTICO_BARRIDO_110_VIDEOS_TOYOTA.pdf")
PDF_EJEMPLO = os.path.join(OUT_DIR, "EJEMPLO_MANUAL_RAPIDO_TOYOTA_HIBRIDO.pdf")

# Paleta
ORANGE = (0.918, 0.345, 0.047)     # #EA580C
ORANGE_SOFT = (1.000, 0.969, 0.929)# #FFF7ED
ORANGE_BDR = (0.992, 0.729, 0.455) # #FDBA74
RED = (0.725, 0.110, 0.110)        # #B91C1C
RED_SOFT = (0.996, 0.949, 0.949)   # #FEF2F2
RED_BORDER = (0.937, 0.267, 0.267) # #EF4444
DARK = (0.059, 0.090, 0.165)       # #0F172A
TEXT = (0.118, 0.161, 0.231)       # #1E293B
MUTED = (0.392, 0.455, 0.545)      # #64748B
CARD_BG = (0.973, 0.980, 0.988)    # #F8FAFC
CARD_BORDER = (0.886, 0.910, 0.941)# #E2E8F0
BLUE_SOFT = (0.937, 0.965, 1.000)  # #EFF6FF
BLUE_ACC = (0.114, 0.306, 0.847)   # #1D4ED8
GREEN_SOFT = (0.941, 0.992, 0.957) # #F0FDF4
GREEN_ACC = (0.086, 0.502, 0.239)  # #15803D
AMBER_SOFT = (1.000, 0.984, 0.922) # #FFFBEB
AMBER_ACC = (0.706, 0.325, 0.035)  # #B45309
WHITE = (1.0, 1.0, 1.0)


def pdf_escape(text: str) -> str:
    replacements = {
        "\u2014": "-",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": "<<",
        "\u201d": ">>",
        "\u00ab": "<<",
        "\u00bb": ">>",
        "\u2022": "\x95",
        "\u2026": "...",
        "\u2192": "->",
        "\u20ac": "\x80",
        "\u00b0": "\xb0",
        "\u00ba": "\xba",
        "\u00aa": "\xaa",
        "\u00bf": "\xbf",
        "\u00a1": "\xa1",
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

    def new_page(self):
        self.buf = []

    def end_page(self):
        self.pages.append("".join(self.buf))
        self.buf = []

    def fill_rgb(self, rgb):
        self.buf.append(f"{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} rg\n")

    def stroke_rgb(self, rgb):
        self.buf.append(f"{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} RG\n")

    def lw(self, v):
        self.buf.append(f"{v:.2f} w\n")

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

    def header(self, kicker, page_num, total_pages, title, subtitle, accent=ORANGE):
        self.fill_rgb(DARK)
        self.rect(0, self.h - 74, self.w, 74, fill=True, stroke=False)
        self.fill_rgb(accent)
        self.rect(0, self.h - 78, self.w, 4, fill=True, stroke=False)

        self.text(36, self.h - 24, kicker, 7.8, "F2", (0.88, 0.90, 0.94))
        self.text(self.w - 92, self.h - 24, f"PÁG. {page_num} DE {total_pages}", 7.8, "F2", (0.99, 0.85, 0.72))
        self.text(36, self.h - 46, title, 15.2, "F2", WHITE)
        self.text(36, self.h - 62, subtitle, 8.6, "F1", (0.82, 0.86, 0.92))

    def footer(self, note):
        self.stroke_rgb(CARD_BORDER)
        self.lw(0.6)
        self.line(36, 34, self.w - 36, 34)
        self.text(36, 22, note, 7.1, "F1", MUTED)

    def draw_card(self, x, y_top, w, title, items, accent=ORANGE, bg=CARD_BG, border=CARD_BORDER,
                  title_size=9.7, body_size=8.2, lead_h=11.3, pad=10, alert_style=False, bullet=True):
        inner_w = w - 2 * pad - 6
        rendered = []
        total_lines = 0
        for lead, body in items:
            if bullet:
                full = f"• {lead}: {body}" if lead else f"• {body}"
            else:
                full = f"{lead}: {body}" if lead else body
            lines = self.wrap_lines(full, inner_w, body_size, is_bold=False)
            rendered.append((lead, body, lines))
            total_lines += len(lines)

        box_h = pad + 16 + total_lines * lead_h + max(0, len(items) - 1) * 2.5 + pad - 2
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
                prefix_target = (f"• {lead}:" if bullet else f"{lead}:") if lead else ""
                if i == 0 and lead and ln.startswith(prefix_target):
                    rest = ln[len(prefix_target):]
                    self.text(x + pad + 4, cy, prefix_target, body_size, "F2", RED if alert_style else DARK)
                    pw = len(prefix_target) * body_size * 0.50
                    self.text(x + pad + 4 + pw + 1.5, cy, rest, body_size, "F1", TEXT)
                else:
                    self.text(x + pad + 4, cy, ln, body_size, "F1", TEXT)
                cy -= lead_h
            cy -= 2.5
        return y_bot

    def draw_prompt_box(self, x, y_top, w, label, prompt_text, accent=BLUE_ACC, bg=BLUE_SOFT, border=(0.749, 0.859, 0.996)):
        inner_w = w - 24
        lines = self.wrap_lines(prompt_text, inner_w, 8.2, is_bold=False)
        box_h = 26 + len(lines) * 11.4 + 10
        y_bot = y_top - box_h

        self.fill_rgb(bg)
        self.stroke_rgb(border)
        self.lw(0.9)
        self.rect(x, y_bot, w, box_h, fill=True, stroke=True)
        self.fill_rgb(accent)
        self.rect(x, y_bot, 4, box_h, fill=True, stroke=False)

        self.text(x + 12, y_top - 14, label, 8.4, "F2", accent)
        cy = y_top - 28
        for ln in lines:
            self.text(x + 12, cy, ln, 8.2, "F1", DARK)
            cy -= 11.4
        return y_bot

    def draw_table(self, x, y_top, w, headers, rows, col_ratios, row_h=17.5, font_size=7.9):
        col_ws = [w * r for r in col_ratios]
        self.fill_rgb(DARK)
        self.rect(x, y_top - row_h, w, row_h, fill=True, stroke=False)
        cx = x
        for i, htxt in enumerate(headers):
            self.text(cx + 6, y_top - 11.5, htxt, font_size, "F2", WHITE)
            cx += col_ws[i]

        cy = y_top - row_h
        for r_idx, row in enumerate(rows):
            bg = WHITE if r_idx % 2 == 0 else CARD_BG
            self.fill_rgb(bg)
            self.stroke_rgb(CARD_BORDER)
            self.lw(0.5)
            self.rect(x, cy - row_h, w, row_h, fill=True, stroke=True)
            cx = x
            for i, cell in enumerate(row):
                fnt = "F2" if i == 0 else "F1"
                clr = DARK if i == 0 else TEXT
                self.text(cx + 6, cy - 11.5, cell, font_size, fnt, clr)
                cx += col_ws[i]
            cy -= row_h
        return cy

    def save(self, path):
        objects = [b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"]
        num_pages = len(self.pages)
        kids = " ".join(f"{5 + 2 * i} 0 R" for i in range(num_pages))
        objects.append(f"2 0 obj\n<< /Type /Pages /Kids [{kids}] /Count {num_pages} >>\nendobj\n".encode("latin-1"))
        objects.append(b"3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n")
        objects.append(b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n")
        for i, stream in enumerate(self.pages):
            pid = 5 + 2 * i
            cid = pid + 1
            data = stream.encode("latin-1")
            objects.append(
                f"{pid} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.w:.2f} {self.h:.2f}] "
                f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {cid} 0 R >>\nendobj\n".encode("latin-1")
            )
            objects.append(
                f"{cid} 0 obj\n<< /Length {len(data)} >>\nstream\n".encode("latin-1") + data + b"\nendstream\nendobj\n"
            )
        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for obj in objects:
            offsets.append(len(out))
            out.extend(obj)
        xref = len(out)
        out.extend(f"xref\n0 {len(objects) + 1}\n".encode("latin-1"))
        out.extend(b"0000000000 65535 f \n")
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
        out.extend(f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("latin-1"))
        with open(path, "wb") as f:
            f.write(out)


def build_caso_practico():
    pdf = NativePDF()
    M = 36
    W = pdf.w - 2 * M
    FOOT = "ECOSISTEMA GOOGLE IA · PUERTA 2: TALLERES Y PROYECTOS · TALLER #10 (VÁLIDO PARA CUALQUIER COCHE O TEMA) · 22/12/2026"

    # PÁGINA 1: EL PROBLEMA Y EL PROCESO COMPLETO (PASOS 0 A 5)
    pdf.new_page()
    pdf.header(
        "ECOSISTEMA GOOGLE IA  |  PUERTA 2: TALLERES Y PROYECTOS  |  TALLER #10",
        1, 2,
        "De 110 vídeos de YouTube a 3 páginas útiles",
        "Caso real: Toyota Híbrido (124 vídeos revisados -> 110 filtrados -> 1 manual de 3 págs. sin ver ni un vídeo)",
        accent=ORANGE
    )

    y = pdf.h - 94

    # Cifras del caso real
    pdf.text(M, y, "EL PROBLEMA REAL QUE RESOLVEMOS (EJEMPLO TOYOTA)", 8.5, "F2", DARK)
    y -= 8
    y = pdf.draw_table(
        M, y, W,
        headers=["Canal revisado", "Vídeos totales", "Vídeos de Toyota", "Qué ocurrió"],
        rows=[
            ["@toyotaaldia", "75", "75 (100%)", "Todos centrados en Toyota (mantenimiento, trucos, híbridos)."],
            ["@autoderrape", "49", "35 (24 + 11 mixtos)", "14 descartados por ser de otras marcas. Mucho detalle técnico."],
            ["TOTAL PROCESADO", "124 vídeos", "110 vídeos (~30 h)", "Imposible verlos todos; incluso leer 110 resúmenes agota."],
        ],
        col_ratios=[0.24, 0.16, 0.22, 0.38],
        row_h=17.5,
        font_size=7.8
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "Por qué NO basta con pedirle 'un resumen de cada vídeo'",
        [
            ("Muchos temas se repiten", "Ambos canales hablan de lo mismo con títulos distintos (batería 12V, frío, aceite 0W-20, llantas 17\" vs 19\", funciones ocultas...)."),
            ("La lista de 110 líneas sigue siendo un rollo", "Cuando tienes más de 100 vídeos, el verdadero valor NO es hacer una lista larga, sino destilar las reglas prácticas en 3 páginas."),
            ("Sirve para el coche de cada alumno", "El mismo proceso funciona para cualquier marca/modelo (Renault, Hyundai, Kia, Seat, Peugeot, Ford, Honda, Volkswagen, Toyota...)."),
        ],
        accent=RED, bg=RED_SOFT, border=(0.988, 0.647, 0.647)
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "El procedimiento completo en 6 pasos (0 -> 5)",
        [
            ("PASO 0 · Buscar canales de TU coche", "Si no conoces ningún canal en YouTube de tu marca/modelo, pídele primero a Antigravity que busque en YouTube 2 o 3 canales fiables en español dedicados a tu coche."),
            ("PASO 1 · Conectar Chrome", "Abre Google Chrome, entra en chrome://inspect/#remote-debugging y marca la casilla de depuración remota. Pulsa 'Allow' cuando Antigravity se conecte."),
            ("PASO 2 · Barrido completo de la pestaña Vídeos", "Antigravity recorre la pestaña Vídeos haciendo scroll hasta abajo, extrae título exacto, enlace, duración, fecha y descripción de todos los vídeos (en nuestro caso: 124 totales -> 110 de Toyota)."),
            ("PASO 3 · Honestidad con las transcripciones", "Si YouTube no permite leer la transcripción en un vídeo, la IA lo avisa y resume únicamente el título y la descripción real, SIN inventar datos."),
            ("PASO 4 · Poner tus 4 reglas de recorte", "Tú le dices en español normal qué NO quieres ver. Ejemplo real aplicado: (1) Tengo un Toyota híbrido · (2) No quiero ver ningún vídeo · (3) No quiero la lista completa de 110 · (4) No quiero comparativas de compra."),
            ("PASO 5 · Obtener un Manual Rápido de 3 páginas (PDF)", "Antigravity agrupa lo útil sin repeticiones en 3 páginas claras: Página 1 (Uso diario y evitar averías), Página 2 (Mantenimiento y taller) y Página 3 (Trucos útiles y señales)."),
        ],
        accent=ORANGE, bg=ORANGE_SOFT, border=ORANGE_BDR
    )

    y -= 13
    y = pdf.draw_card(
        M, y, W,
        "Privacidad y seguridad (10 segundos al terminar)",
        [
            ("Cero código para ti", "Todo se pide en español normal dentro del chat de Antigravity IDE; tú no tocas programas ni scripts."),
            ("Cierra el permiso al acabar", "Cuando tengas tu PDF terminado, vuelve a chrome://inspect/#remote-debugging y desmarca la casilla hasta la próxima vez."),
            ("Criterio de manual", "La IA sintetiza consejos divulgativos de YouTube; si un detalle técnico varía según el año o versión de tu coche, confírmalo siempre en el manual oficial."),
        ],
        accent=GREEN_ACC, bg=GREEN_SOFT, border=(0.733, 0.969, 0.816)
    )

    pdf.footer(FOOT)
    pdf.end_page()

    # PÁGINA 2: PROMPTS LISTOS PARA COPIAR Y REFLEXIÓN EN AULA
    pdf.new_page()
    pdf.header(
        "ECOSISTEMA GOOGLE IA  |  PUERTA 2: TALLERES Y PROYECTOS  |  TALLER #10",
        2, 2,
        "Prompts listos para copiar (para TU coche)",
        "Solo cambia lo que está entre corchetes [ ] y pégalo en Antigravity IDE",
        accent=BLUE_ACC
    )

    y = pdf.h - 94

    y = pdf.draw_prompt_box(
        M, y, W,
        "PROMPT 1 (PASO 0) · SI NO CONOCES CANALES DE YOUTUBE DE TU COCHE",
        "Tengo un [MARCA, MODELO Y MOTOR, ej. Hyundai Tucson híbrido / Toyota híbrido / Seat Arona]. "
        "Busca en YouTube 2 o 3 canales en español fiables y con bastantes vídeos dedicados a este coche "
        "(mantenimiento, uso diario, trucos y averías típicas). Dime el nombre, el enlace de cada canal y por qué lo recomiendas.",
        accent=BLUE_ACC, bg=BLUE_SOFT, border=(0.749, 0.859, 0.996)
    )

    y -= 13
    y = pdf.draw_prompt_box(
        M, y, W,
        "PROMPT 2 (PASOS 1 A 3) · BARRIDO Y FILTRADO EN CHROME",
        "Ya tengo Chrome abierto con la depuración remota activada. Haz un barrido de la pestaña Vídeos de estos canales: "
        "[PEGA AQUÍ LOS ENLACES]. Quédate únicamente con los vídeos que traten sobre [MARCA/MODELO]. "
        "Extrae título, enlace, duración, fecha y descripción real. Si algún vídeo no permite leer su transcripción, "
        "dímelo con honestidad y usa solo el título y la descripción sin inventar nada.",
        accent=ORANGE, bg=ORANGE_SOFT, border=ORANGE_BDR
    )

    y -= 13
    y = pdf.draw_prompt_box(
        M, y, W,
        "PROMPT 3 (PASOS 4 Y 5) · DE 100+ VÍDEOS A UN PDF DE 3 PÁGINAS",
        "Con todo lo que has encontrado, NO me des la lista completa de vídeos porque es muy larga. "
        "Mis condiciones son: (1) Tengo un [MARCA/MODELO], (2) No quiero ver ningún vídeo, "
        "(3) No quiero la lista de vídeos y (4) No quiero comparativas de compra ni otras marcas. "
        "Elimina temas repetidos y créame un PDF corto y práctico de 3 páginas (Manual Rápido del Dueño): "
        "Página 1: uso diario y evitar averías caras · Página 2: mantenimiento, consumo y taller · "
        "Página 3: trucos útiles, funciones ocultas y qué es normal o señal de alerta.",
        accent=GREEN_ACC, bg=GREEN_SOFT, border=(0.733, 0.969, 0.816)
    )

    y -= 15
    y = pdf.draw_card(
        M, y, W,
        "Idea extra: también funciona para cualquier otra afición o tema",
        [
            ("Cocina y salud", "«De 80 vídeos de cocina mediterránea, dame 1 PDF de 3 páginas con 10 reglas para cocinar sin sal y trucos de ahorro de tiempo.»"),
            ("Jardinería o bricolaje", "«Busca 2 canales sobre cuidado de plantas de terraza y resúmeme en 3 páginas el calendario anual de riego y poda.»"),
            ("Tecnología o viajes", "«De 2 canales sobre fotografía con móvil, sácame solo los 12 trucos que sí mejoran las fotos familiares.»"),
        ],
        accent=AMBER_ACC, bg=AMBER_SOFT, border=(0.988, 0.827, 0.302)
    )

    y -= 15
    y = pdf.draw_card(
        M, y, W,
        "3 preguntas clave para dialogar en el aula",
        [
            ("1) ¿Para qué tema?", "Además de tu coche, ¿sobre qué asunto te ahorraría más horas convertir 100 vídeos en 3 páginas útiles?"),
            ("2) ¿Qué filtro añadirías?", "En el Prompt 3, ¿qué tipo de vídeos descartarías tú (compras, publicidad, modelos antiguos, reparaciones difíciles...)?"),
            ("3) ¿Por qué es mejor así?", "¿Qué ventaja ves en pedir un Manual Rápido sin repeticiones frente a leer una lista de 110 resúmenes sueltos?"),
        ],
        accent=DARK, bg=CARD_BG, border=CARD_BORDER, bullet=False
    )

    y -= 14
    pdf.fill_rgb(DARK)
    pdf.rect(M, y - 40, W, 40, fill=True, stroke=False)
    pdf.text(M + 14, y - 15, "EJEMPLO REAL TERMINADO DISPONIBLE EN ESTA MISMA TARJETA:", 8.2, "F2", (0.99, 0.85, 0.72))
    pdf.text(
        M + 14, y - 29,
        "Abre el segundo botón (EJEMPLO_MANUAL_RAPIDO_TOYOTA_HIBRIDO.pdf) para ver el resultado real de 3 páginas.",
        8.2, "F1", WHITE
    )

    pdf.footer(FOOT)
    pdf.end_page()
    pdf.save(PDF_CASO)
    print(f"OK: {PDF_CASO} ({os.path.getsize(PDF_CASO)} bytes, {len(pdf.pages)} págs.)")


def build_ejemplo_toyota():
    pdf = NativePDF()
    M = 36
    W = pdf.w - 2 * M
    FOOT = "EJEMPLO REAL DEL TALLER #10 · TOYOTA HÍBRIDO · Síntesis de @autoderrape y @toyotaaldia (110 vídeos) · Algunos detalles varían según año/versión."

    # PÁGINA 1
    pdf.new_page()
    pdf.header(
        "EJEMPLO REAL TERMINADO  |  MANUAL RÁPIDO  |  TOYOTA HÍBRIDO",
        1, 3,
        "1. Uso diario y evitar averías caras",
        "Cambio D / B / N, apagado correcto, batería de 12V, coche parado y arranque en frío",
        accent=RED
    )

    y = pdf.h - 94
    pdf.text(M, y, "POSICIONES DEL CAMBIO EN UN TOYOTA HÍBRIDO (QUÉ USAR EN CADA SITUACIÓN)", 8.5, "F2", DARK)
    y -= 8
    y = pdf.draw_table(
        M, y, W,
        headers=["Situación", "Posición", "Por qué (dato práctico clave)"],
        rows=[
            ["Ciudad, autovía y atascos", "D", "La D ya regenera energía y carga la batería sola al levantar el pie."],
            ["Bajadas largas / puertos", "B", "Aumenta la retención del motor y protege los frenos. No la dejes puesta siempre."],
            ["Túnel de lavado", "N", "Solo si lo exige el rodillo; en N la batería NO se carga aunque el motor gire."],
            ["Aparcar (llano o cuesta)", "Freno + P", "Primero frena, activa freno de estacionamiento y luego P (sin cargar peso en la caja)."],
        ],
        col_ratios=[0.28, 0.14, 0.58],
        row_h=17.5,
        font_size=7.9
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "Cómo apagar correctamente tu Toyota híbrido (protege la transmisión)",
        [
            ("No pongas P en movimiento", "Detén por completo el coche antes de pasar a P; hacerlo rodando golpea el trinquete de aparcamiento."),
            ("Orden en pendiente", "1) Pisa freno a fondo  ->  2) Pon freno de mano/eléctrico  ->  3) Pasa a P  ->  4) Suelta freno  ->  5) Apaga."),
            ("Evita apoyos en la caja", "Si sueltas el freno antes del freno de mano, todo el peso del coche descansa sobre el trinquete de la caja."),
            ("Tras autovía / cuesta", "Espera unos segundos detenido antes de apagar y evita hábitos bruscos que desgastan sin avisar en el tablero."),
            ("No esperes a medio encender", "Arranca directamente hasta ver READY (pisa freno + botón); no abuses del modo contacto sin READY."),
        ],
        accent=BLUE_ACC, bg=BLUE_SOFT, border=(0.749, 0.859, 0.996)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Si vas a dejar tu Toyota parado 2 semanas (la clave es la batería de 12V)",
        [
            ("Mito aclarado", "En 2 semanas parada NO muere la batería híbrida grande; la que suele descargarse es la auxiliar de 12V."),
            ("Antes de irte", "Haz un trayecto real de 30 min o más (mejor autovía) 1-2 días antes; los trayectos cortos no cargan del todo la 12V."),
            ("Accesorios fuera", "Desenchufa dashcams, localizadores, cargadores OBD y comprueba luces, puertas y maletero bien cerrados."),
            ("Llave lejos y en ahorro", "Guarda ambas llaves lejos del coche y activa el modo ahorro de pila (mantener cerrar + 2 veces abrir)."),
            ("No desconectes la 12V", "Para 2 semanas no hace falta desconectar bornes (Toyota lo reserva para más de 30 días)."),
            ("Si al volver no arranca", "Usa la llave metálica oculta, localiza el punto positivo en la caja de fusibles si procede y arranca con pinzas/arrancador. Luego conduce 30 min o más."),
        ],
        accent=AMBER_ACC, bg=AMBER_SOFT, border=(0.988, 0.827, 0.302)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "PELIGRO MORTAL: NUNCA DEJES EL COCHE EN 'READY' DENTRO DE UN GARAJE CERRADO",
        [
            ("", "Aunque al principio el híbrido esté en silencio, el motor de gasolina puede arrancar solo sin aviso y acumular monóxido de carbono mortal. Si recargas la batería en modo READY, hazlo siempre al aire libre y vigilado."),
        ],
        accent=RED, bg=RED_SOFT, border=RED_BORDER, alert_style=True
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Modos de conducción, frenado y frío (lo que SÍ ahorra y cuida la batería)",
        [
            ("No calientes al ralentí", "En mañanas frías no dejes el coche 10 minutos parado calentando. Arranca y circula suave los primeros minutos: el sistema alcanza temperatura solo y evita humedad/consumo extra."),
            ("Calefacción en invierno", "Ponerla a tope nada más arrancar mantiene encendido el motor térmico más tiempo. Los asientos calefactados gastan menos energía."),
            ("Cuidado con el botón EV", "El modo EV forzado apenas dura ~1 km; abusar de él puede vaciar la batería y acabar empeorando el consumo."),
            ("ECO vs Normal vs Sport", "ECO suaviza el acelerador y ayuda en ciudad/atascos; Normal es el equilibrio diario; Sport reserva respuesta puntual."),
            ("Acelera y frena progresivo", "Frenadas suaves maximizan la regeneración sin desgastar pastillas; evita acelerones bruscos repetidos."),
        ],
        accent=GREEN_ACC, bg=GREEN_SOFT, border=(0.733, 0.969, 0.816)
    )

    pdf.footer(FOOT)
    pdf.end_page()

    # PÁGINA 2
    pdf.new_page()
    pdf.header(
        "EJEMPLO REAL TERMINADO  |  MANUAL RÁPIDO  |  TOYOTA HÍBRIDO",
        2, 3,
        "2. Mantenimiento, consumo y taller",
        "Aceite, gasolina, puntos críticos del híbrido, revisión trimestral y cómo evitar sobrecostes",
        accent=RED
    )

    y = pdf.h - 94
    y = pdf.draw_card(
        M, y, W,
        "Aceite, viscosidad y gasolina (guía directa)",
        [
            ("Respeta la viscosidad", "Los híbridos modernos de Toyota trabajan con aceites muy finos (ej. 0W-20 o 0W-16 según motor y manual). No subas viscosidad por costumbre sin comprobar lo que exige el fabricante y tu garantía."),
            ("Ojo a trayectos cortos", "Hacer solo recorridos muy breves en frío puede acumular humedad/dilución en el aceite. Conviene realizar de vez en cuando un trayecto más largo que caliente bien el motor."),
            ("Gasolina recomendada", "Usa siempre el octanaje que indica la tapa del depósito/manual. Pagar premium no aporta ventaja real si el motor está diseñado para gasolina normal."),
            ("No apures ni abuses de aditivos", "Evita limpiadores de inyectores genéricos incompatibles y reposta con criterio."),
        ],
        accent=BLUE_ACC, bg=BLUE_SOFT, border=(0.749, 0.859, 0.996)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Puntos críticos exclusivos del sistema híbrido (que casi nadie vigila)",
        [
            ("Rejilla y filtro de la batería", "NO tapes nunca la rejilla de ventilación de la batería híbrida (zona trasera/asiento según modelo). Limpia o revisa su filtro periódicamente: el calor es el enemigo número uno de la batería."),
            ("Dos circuitos de refrigerante", "El híbrido lleva circuito del motor térmico Y circuito del inversor/sistema híbrido. Ambos se vigilan con el líquido especificado por Toyota."),
            ("Batería de 12V (sin alternador)", "Suele durar 3-5 años. En un híbrido NO hay alternador clásico: solo se recarga cuando el coche está en READY."),
            ("Motores turbo Toyota (si es tu caso)", "En versiones turbo no híbridas, vigila especialmente dilución de gasolina en aceite y carbonilla en válvulas de admisión en conducción urbana."),
        ],
        accent=RED, bg=RED_SOFT, border=(0.988, 0.647, 0.647)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Piezas y sensores que disparan el consumo sin encender testigo",
        [
            ("Presión de neumáticos", "El frío baja la presión y dispara consumo y desgaste. Revísala según la pegatina del marco de la puerta del conductor."),
            ("Caudalímetro (sensor MAF)", "Si se ensucia, el motor mide mal el aire y quema más gasolina sin dar luz de avería clara."),
            ("Otros sospechosos habituales", "Filtro de aire sucio, sonda lambda fatigada, bujías pasadas de plazo e inyectores."),
            ("Precaución con sensores", "Limpia solo lo que corresponda (y con producto específico si sabes hacerlo); no manipules sensores delicados ni su cableado sin criterio."),
        ],
        accent=AMBER_ACC, bg=AMBER_SOFT, border=(0.988, 0.827, 0.302)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Revisión rápida cada 3 meses (5 minutos sin herramientas)",
        [
            ("Líquidos bajo el capó", "Nivel visual de refrigerante del motor, refrigerante del inversor, líquido de frenos y limpiaparabrisas."),
            ("Neumáticos y llantas", "Presión en frío, desgaste uniforme de la banda y posibles bultos o cortes tras baches."),
            ("Rejilla de batería y juntas", "Aspira pelusas de la rejilla de ventilación de la batería híbrida y comprueba escobillas."),
            ("Edad de la batería de 12V", "Si supera los 3 años o notas lentitud/avisos raros al arrancar, conviene comprobar su estado antes del invierno o de un viaje largo."),
        ],
        accent=GREEN_ACC, bg=GREEN_SOFT, border=(0.733, 0.969, 0.816)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Taller oficial y repuestos en España: qué preguntar antes de autorizar",
        [
            ("Revisa extras antes de firmar", "Cuestiona presupuestos que incluyan limpiezas del sistema de combustible, cambios adelantados de filtros, líquido de frenos o aceite de transmisión sin justificación por manual o diagnóstico."),
            ("Repuestos originales vs equivalentes", "Filtros, escobillas, pastillas o bujías suelen ser equivalentes en proveedores de primer equipo; pregunta cuándo compensa pieza original."),
            ("Garantía Toyota Relax / batería", "En España, pasar las revisiones oficiales dentro de plazo permite extender la garantía (incluida la cobertura del sistema híbrido hasta los límites vigentes del programa). Valora el ahorro de taller frente a perder esa protección."),
        ],
        accent=DARK, bg=CARD_BG, border=CARD_BORDER
    )

    y -= 14
    pdf.fill_rgb(DARK)
    pdf.rect(M, y - 42, W, 42, fill=True, stroke=False)
    pdf.text(M + 14, y - 16, "REGLA DE ORO DEL MANTENIMIENTO:", 8.4, "F2", (0.98, 0.80, 0.80))
    pdf.text(M + 14, y - 30, "Antes de decir 'sí' a un extra fuera de la revisión programada, pide que te enseñen la pauta exacta del manual.", 8.3, "F1", WHITE)

    pdf.footer(FOOT)
    pdf.end_page()

    # PÁGINA 3
    pdf.new_page()
    pdf.header(
        "EJEMPLO REAL TERMINADO  |  MANUAL RÁPIDO  |  TOYOTA HÍBRIDO",
        3, 3,
        "3. Trucos útiles, funciones ocultas y señales",
        "Llave inteligente, botón de voz del volante, trucos de invierno, llantas y qué es normal en un híbrido",
        accent=RED
    )

    y = pdf.h - 94
    y = pdf.draw_card(
        M, y, W,
        "Llave inteligente y botón de voz del volante",
        [
            ("Llave metálica escondida", "Dentro del mando inteligente va una llave física para abrir la puerta si se agota la batería de 12V o la pila del mando (en algunos modelos la cerradura va bajo una tapita en la manilla)."),
            ("Modo ahorro de pila del mando", "En muchos Toyota: mantén pulsado CERRAR y pulsa 2 veces ABRIR (la luz parpadea 4 veces). Se reactiva pulsando cualquier botón. Reduce consumo y protege frente a robo por amplificación."),
            ("Doble función botón de voz", "Toque CORTO en el volante = asistente propio de Toyota. Pulsación LARGA = Siri (CarPlay) o Google Assistant (Android Auto)."),
            ("Si falla la pulsación larga", "Revisa la conexión del cable/CarPlay-Android Auto y si el ventilador apunta al micrófono del techo interfiriendo en el reconocimiento de voz."),
        ],
        accent=BLUE_ACC, bg=BLUE_SOFT, border=(0.749, 0.859, 0.996)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Funciones prácticas de invierno y confort (según modelo/año)",
        [
            ("Desempañador + A/C oculto", "Al pulsar desempañado delantero, el coche activa el aire acondicionado en segundo plano para secar el cristal más rápido."),
            ("Aviso de hielo (3 °C)", "El testigo de temperatura baja avisa cuando puede haber placas de hielo en la carretera."),
            ("Climatización remota MyToyota", "Si tu versión la incluye, permite precalentar o enfriar el habitáculo antes de bajar al coche."),
            ("Escobillas y retrovisores", "Evita despegar escobillas heladas en seco y activa luneta/retrovisores calefactados con heladas."),
            ("Reinicio de elevalunas (30 s)", "Si tras cambiar/descargar la batería de 12V un elevalunas pierde la función automática de un toque, suele reprogramarse manteniéndolo arriba/abajo unos segundos."),
            ("Control de tracción en nieve", "Si te quedas atrapado en nieve/barro, desactivar puntualmente el control de tracción puede ayudar a avanzar (reactívalo enseguida)."),
            ("Tapa del parachoques y anilla", "La anilla de remolque suele ir en el maletero y se rosca bajo una pequeña tapa en el parachoques."),
        ],
        accent=GREEN_ACC, bg=GREEN_SOFT, border=(0.733, 0.969, 0.816)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Llantas, neumáticos y cámaras/accesorios",
        [
            ("Llantas 17\" vs 19\"", "Las llantas grandes (19\") son más caras de calzar, absorben peor los baches, aumentan ligeramente el consumo y se rozan más fácil con bordillos. Si llevas 19\", extrema el cuidado en badenes y baches."),
            ("Versiones AWD-i (tracción total)", "Vigila la diferencia de desgaste entre neumáticos: en tracción total a veces no conviene sustituir una sola rueda muy gastada junto a otras nuevas."),
            ("Cámara / dashcam externa", "Si añades una dashcam que grabe con el coche aparcado, recuerda que alimentarla continuamente puede descargar la batería de 12V."),
        ],
        accent=AMBER_ACC, bg=AMBER_SOFT, border=(0.988, 0.827, 0.302)
    )

    y -= 12
    y = pdf.draw_card(
        M, y, W,
        "Qué es NORMAL en un Toyota híbrido vs. cuándo sí conviene parar",
        [
            ("NORMAL: Zumbido marcha atrás", "En la e-CVT no hay engranaje de reversa: el coche retrocede invirtiendo el giro del motor eléctrico. El zumbido (y aviso acústico AVAS) es normal."),
            ("NORMAL: Óxido superficial frenos", "Tras lluvia o días parado, los discos pueden rascar ligeramente al frenar. Desaparece tras unas frenadas suaves en sitio seguro."),
            ("NORMAL: Arranca/para en parado", "El motor térmico se enciende y apaga solo para calentar, recargar o climatizar; el motor-generador lo arranca suavemente."),
            ("ALERTA: Testigos rojos / ruidos fuertes", "Si aparece testigo rojo de presión de aceite, sobrecalentamiento o fallo grave del sistema híbrido, o escuchas golpes metálicos anómalos, detente en lugar seguro y solicita asistencia."),
        ],
        accent=RED, bg=RED_SOFT, border=(0.988, 0.647, 0.647)
    )

    y -= 14
    pdf.text(M, y, "RESUMEN EXPRESS EN 5 FRASES (LO QUE NO SE TE PUEDE OLVIDAR)", 8.5, "F2", DARK)
    y -= 8
    y = pdf.draw_table(
        M, y, W,
        headers=["#", "Regla práctica para tu Toyota híbrido"],
        rows=[
            ["1", "Conduce en D casi siempre; reserva B para bajadas largas y N solo para rodillos de túnel de lavado."],
            ["2", "En cuesta: freno a fondo -> freno de estacionamiento -> P -> soltar freno -> apagar."],
            ["3", "Si va a estar 2 semanas parado, cuida la batería de 12V y guarda las llaves lejos en modo ahorro."],
            ["4", "Nunca dejes el coche en READY dentro de un garaje cerrado (riesgo mortal de monóxido de carbono)."],
            ["5", "No calientes el motor al ralentí en frío y mantén limpia la rejilla/filtro de la batería híbrida."],
        ],
        col_ratios=[0.06, 0.94],
        row_h=17.5,
        font_size=7.9
    )

    pdf.footer(FOOT)
    pdf.end_page()
    pdf.save(PDF_EJEMPLO)
    print(f"OK: {PDF_EJEMPLO} ({os.path.getsize(PDF_EJEMPLO)} bytes, {len(pdf.pages)} págs.)")


if __name__ == "__main__":
    build_caso_practico()
    build_ejemplo_toyota()
