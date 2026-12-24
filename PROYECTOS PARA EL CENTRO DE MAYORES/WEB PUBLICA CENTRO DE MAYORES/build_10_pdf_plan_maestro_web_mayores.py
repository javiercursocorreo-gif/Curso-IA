#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_10_pdf_plan_maestro_web_mayores.py
Genera '10_PLAN_MAESTRO_PASO_A_PASO_WEB_MAYORES.pdf' (2 págs. A4, Python estándar nativo)
Secuencia completa de principio a fin (desde cero) para los alumnos,
detallando para cada una de las 7 losetas de 05_WEB_PUBLICA_CENTRO_MAYORES.html
y el gestor backend 05B qué herramientas Google se aplican y en qué orden se aprenden.
"""

import os
import textwrap

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_OUT = os.path.join(OUT_DIR, "10_PLAN_MAESTRO_PASO_A_PASO_WEB_MAYORES.pdf")

BLUE = (0.008, 0.518, 0.780)
BLUE_SOFT = (0.941, 0.976, 1.000)
BLUE_BDR = (0.490, 0.827, 0.988)
GREEN = (0.086, 0.502, 0.239)
GREEN_SOFT = (0.941, 0.992, 0.957)
GREEN_BDR = (0.525, 0.937, 0.675)
PURPLE = (0.576, 0.200, 0.918)
PURPLE_SOFT = (0.980, 0.961, 1.000)
PURPLE_BDR = (0.847, 0.706, 0.996)
PINK = (0.859, 0.153, 0.467)
PINK_SOFT = (0.992, 0.949, 0.973)
PINK_BDR = (0.976, 0.659, 0.831)
AMBER = (0.706, 0.325, 0.035)
AMBER_SOFT = (1.000, 0.984, 0.922)
AMBER_BDR = (0.988, 0.827, 0.302)
ORANGE = (0.761, 0.255, 0.047)
ORANGE_SOFT = (1.000, 0.969, 0.929)
ORANGE_BDR = (0.992, 0.729, 0.455)
DARK = (0.059, 0.090, 0.165)
TEXT = (0.118, 0.161, 0.231)
MUTED = (0.392, 0.455, 0.545)
CARD_BG = (0.973, 0.980, 0.988)
CARD_BDR = (0.886, 0.910, 0.941)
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
        self.w, self.h, self.pages, self.buf = w, h, [], []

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

    def header(self, kicker, page_num, total_pages, title, subtitle, accent=BLUE):
        self.fill_rgb(DARK)
        self.rect(0, self.h - 72, self.w, 72, fill=True, stroke=False)
        self.fill_rgb(accent)
        self.rect(0, self.h - 76, self.w, 4, fill=True, stroke=False)
        self.text(32, self.h - 22, kicker, 7.6, "F2", (0.729, 0.902, 0.992))
        self.text(self.w - 86, self.h - 22, f"PÁG. {page_num} DE {total_pages}", 7.6, "F2", (0.75, 0.91, 0.99))
        self.text(32, self.h - 44, title, 14.3, "F2", WHITE)
        self.text(32, self.h - 60, subtitle, 8.3, "F1", (0.85, 0.89, 0.94))

    def footer(self, note):
        self.stroke_rgb(CARD_BDR)
        self.lw(0.6)
        self.line(32, 30, self.w - 32, 30)
        self.text(32, 19, note, 6.9, "F1", MUTED)

    def draw_card(self, x, y_top, w, title, items, accent=BLUE, bg=CARD_BG, border=CARD_BDR,
                  title_size=9.3, body_size=8.0, lead_h=10.8, pad=8.0, bullet=True):
        inner_w = w - 2 * pad - 6
        rendered = []
        total_lines = 0
        for lead, body in items:
            full = (f"• {lead}: {body}" if lead else f"• {body}") if bullet else (f"{lead}: {body}" if lead else body)
            lines = self.wrap_lines(full, inner_w, body_size)
            rendered.append((lead, lines))
            total_lines += len(lines)

        box_h = pad + 13 + total_lines * lead_h + max(0, len(items) - 1) * 2.3 + pad - 2
        y_bot = y_top - box_h
        self.fill_rgb(bg)
        self.stroke_rgb(border)
        self.lw(0.75)
        self.rect(x, y_bot, w, box_h, fill=True, stroke=True)
        self.fill_rgb(accent)
        self.rect(x, y_bot, 4, box_h, fill=True, stroke=False)
        self.text(x + pad + 4, y_top - pad - 7.5, title, title_size, "F2", DARK)
        self.stroke_rgb(border)
        self.lw(0.45)
        self.line(x + pad + 4, y_top - pad - 11.5, x + w - pad, y_top - pad - 11.5)
        cy = y_top - pad - 22
        for lead, lines in rendered:
            for i, ln in enumerate(lines):
                target = (f"• {lead}:" if bullet else f"{lead}:") if lead else ""
                if i == 0 and lead and ln.startswith(target):
                    self.text(x + pad + 4, cy, target, body_size, "F2", DARK)
                    pw = len(target) * body_size * 0.50
                    self.text(x + pad + 4 + pw + 1.5, cy, ln[len(target):], body_size, "F1", TEXT)
                else:
                    self.text(x + pad + 4, cy, ln, body_size, "F1", TEXT)
                cy -= lead_h
            cy -= 2.3
        return y_bot

    def draw_loseta(self, x, y_top, w, title, estado, herramientas, contenido, accent, bg, border):
        pad = 7.0
        inner_w = w - 2 * pad - 6
        l_herr = self.wrap_lines(f"Herramientas Google: {herramientas}", inner_w, 7.7)
        l_cont = self.wrap_lines(f"Qué lleva: {contenido}", inner_w, 7.7)
        lead_h = 10.1
        box_h = pad + 14 + (len(l_herr) + len(l_cont)) * lead_h + 6 + pad
        y_bot = y_top - box_h
        self.fill_rgb(bg)
        self.stroke_rgb(border)
        self.lw(0.75)
        self.rect(x, y_bot, w, box_h, fill=True, stroke=True)
        self.fill_rgb(accent)
        self.rect(x, y_bot, 4.5, box_h, fill=True, stroke=False)
        self.text(x + pad + 4, y_top - pad - 7.5, title, 8.9, "F2", DARK)
        est_w = len(estado) * 4.0 + 10
        self.fill_rgb(WHITE)
        self.stroke_rgb(accent)
        self.lw(0.6)
        self.rect(x + w - est_w - 6, y_top - pad - 10, est_w, 11.5, fill=True, stroke=True)
        self.text(x + w - est_w - 1, y_top - pad - 7, estado, 6.7, "F2", accent)

        cy = y_top - pad - 20.5
        for i, ln in enumerate(l_herr):
            if i == 0 and ln.startswith("Herramientas Google:"):
                self.text(x + pad + 4, cy, "Herramientas Google:", 7.7, "F2", DARK)
                pw = len("Herramientas Google:") * 7.7 * 0.50
                self.text(x + pad + 4 + pw + 1.5, cy, ln[len("Herramientas Google:"):], 7.7, "F1", TEXT)
            else:
                self.text(x + pad + 4, cy, ln, 7.7, "F1", TEXT)
            cy -= lead_h
        cy -= 1.8
        for i, ln in enumerate(l_cont):
            if i == 0 and ln.startswith("Qué lleva:"):
                self.text(x + pad + 4, cy, "Qué lleva:", 7.7, "F2", DARK)
                pw = len("Qué lleva:") * 7.7 * 0.50
                self.text(x + pad + 4 + pw + 1.5, cy, ln[len("Qué lleva:"):], 7.7, "F1", TEXT)
            else:
                self.text(x + pad + 4, cy, ln, 7.7, "F1", TEXT)
            cy -= lead_h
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
    M = 32
    W = pdf.w - 2 * M
    FOOT = "WEB PÚBLICA DEL CENTRO DE MAYORES · PLAN MAESTRO PASO A PASO (DESDE CERO) · 24/12/2026"

    # PÁGINA 1: SECUENCIA COMPLETA DE PASOS (DESDE CERO)
    pdf.new_page()
    pdf.header(
        "PROYECTO FINAL INTEGRADOR  |  WEB PÚBLICA DEL CENTRO DE MAYORES  |  DOC. 10",
        1, 2,
        "Plan Paso a Paso: De Cero al Portal Terminado",
        "Qué herramientas Google aprendemos primero y cómo se unen al final en nuestra Web del Centro",
        accent=BLUE
    )

    y = pdf.h - 88
    y = pdf.draw_card(
        M, y, W,
        "Idea del Proyecto Final (lo que ve el visitante vs. lo que hacemos en clase)",
        [
            ("Para quien visita la web", "Un portal sencillísimo de letra grande, alto contraste y botones gigantes donde consultar viajes, menús, talleres, ayudas, radio y juegos sin tener que saber nada de IA."),
            ("Para nosotros en clase", "La excusa perfecta para unir en un solo proyecto real todo lo que aprendemos con las 4 herramientas de Google: Gemini, NotebookLM, Google Flow y Antigravity."),
        ],
        accent=DARK, bg=CARD_BG, border=CARD_BDR, bullet=False
    )

    y -= 10
    y = pdf.draw_card(
        M, y, W,
        "PASO 0 · Punto de partida YA construido (Base del proyecto)",
        [
            ("Estado", "HECHO (docs. 00 a 07 en esta carpeta)."),
            ("Qué tenemos ya listo", "Presentación (00), formularios de requisitos Frontend y Backend (02), Especificación de Requisitos (03), Análisis Funcional Detallado (04), Web Pública con las 7 losetas y accesibilidad A-/A+/Contraste (05), Gestor Backend con Borrador->Publicado y Modo Aula Limpia (05B), Informe Legal/ICM (06) y Arquitectura de Seguridad (07)."),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR
    )

    y -= 10
    y = pdf.draw_card(
        M, y, W,
        "PASO 1 · Gemini + Google AI Studio (Textos, Mapas, Voz y Juegos 1 jugador)",
        [
            ("Estado", "BASE IMPARTIDA (repaso puntual de voz cuando toque)."),
            ("Qué aprendemos y creamos", "Redactar avisos claros en lectura fácil, organizar excursiones con Google Maps, generar locuciones y botón 'Escuchar' con Google AI Studio, y crear juegos sencillos de 1 jugador en Gemini Canvas."),
        ],
        accent=BLUE, bg=BLUE_SOFT, border=BLUE_BDR
    )

    y -= 10
    y = pdf.draw_card(
        M, y, W,
        "PASO 2 · NotebookLM (Documentos, Guías, Infografías y Radio del Centro)",
        [
            ("Estado", "IMPARTIDO (Monográfico 2 + Menú de Retos)."),
            ("Qué aprendemos y creamos", "Cargar PDFs/normas reales del centro para consultarlos sin inventos, crear guías claras paso a paso, infografías para imprimir y el 'Audio Inmersivo' (la futura Radio del Centro en MP3)."),
        ],
        accent=PURPLE, bg=PURPLE_SOFT, border=PURPLE_BDR
    )

    y -= 10
    y = pdf.draw_card(
        M, y, W,
        "PASO 3 · Google Flow (Imágenes, Restauración, Música y Postales MP4)  [PRÓXIMO]",
        [
            ("Estado", "PENDIENTE DE IMPARTIR ANTES DE AMPLIAR LA WEB."),
            ("Qué aprendemos y creamos", "1) Nano Banana 3 (0 puntos): banners e ilustraciones limpias para las losetas. 2) Restaurar y colorear fotos antiguas del barrio/centro. 3) Flow Music / Lyria 4 + Constructor Postal Musical: bandas sonoras y postales MP4 de 30 s. 4) Opcional: clips de vídeo de 15 s con Omni 1.2 Flash."),
        ],
        accent=PINK, bg=PINK_SOFT, border=PINK_BDR
    )

    y -= 10
    y = pdf.draw_card(
        M, y, W,
        "PASO 4 · Antigravity (Ensamblaje Final, Juegos en Remoto y Backend 05B)",
        [
            ("Estado", "ARRANCADO (en enero 2027 probaremos persistencia en PCs del aula)."),
            ("Qué aprendemos y creamos", "Unir los textos, audios, infografías, imágenes y postales dentro de 05_WEB_PUBLICA y 05B_GESTOR_BACKEND sin tocar datos reales sensibles. Además, crear nuevos juegos en remoto (arquitectura de 6 Mesas por MQTT, como Ajedrez y Damas) para el Rincón de Juegos."),
        ],
        accent=ORANGE, bg=ORANGE_SOFT, border=ORANGE_BDR
    )

    y -= 10
    y = pdf.draw_card(
        M, y, W,
        "PASO 5 · Cierre, Pruebas y Actualización de Guías (Fase 6 pendiente)",
        [
            ("Qué queda para el final", "Alinear las guías del alumno (08) y del profesor (09) con las 2 losetas nuevas (Rincón de Juegos y Radio/Postales/Vídeos), probar todo en móvil/tablet/modo TV y publicar la versión final del curso."),
        ],
        accent=AMBER, bg=AMBER_SOFT, border=AMBER_BDR, bullet=False
    )

    pdf.footer(FOOT)
    pdf.end_page()

    # PÁGINA 2: MAPA LOSETA A LOSETA (LAS 7 LOSETAS + CABECERA/BACKEND)
    pdf.new_page()
    pdf.header(
        "PROYECTO FINAL INTEGRADOR  |  WEB PÚBLICA DEL CENTRO DE MAYORES  |  DOC. 10",
        2, 2,
        "Mapa Loseta a Loseta: Herramientas por Sección",
        "Las 7 losetas reales de 05_WEB_PUBLICA_CENTRO_MAYORES.html más Cabecera y Gestor Backend (05B)",
        accent=GREEN
    )

    y = pdf.h - 86
    losetas = [
        ("1. Excursiones y Viajes", "BASE HECHA · AMPLIAR FLOW",
         "Gemini (itinerario claro) + Google Maps (rutas accesibles) + Flow Nano Banana 3 (banners/postales) + Antigravity (integración).",
         "Calendario de salidas, horarios, punto de encuentro, nivel de dificultad y enlace/mapa del recorrido.",
         GREEN, GREEN_SOFT, GREEN_BDR),
        ("2. Clases y Talleres", "BASE HECHA",
         "Gemini (descripciones claras) + NotebookLM (resúmenes y folletos PDF) + Antigravity (listado en web y actualización).",
         "Horarios semanales, aula, profesor, plazas libres y ficha resumen descargable de cada taller.",
         ORANGE, ORANGE_SOFT, ORANGE_BDR),
        ("3. Cafetería y Menús", "BASE HECHA · AMPLIAR FLOW",
         "Gemini (redacción de menú/alérgenos) + Flow Nano Banana 3 (carteles e ilustraciones a 0 puntos) + Backend 05B (cambio semanal).",
         "Menú diario y semanal en letra grande, alérgenos claros y precios de cafetería.",
         AMBER, AMBER_SOFT, AMBER_BDR),
        ("4. Normas y Secretaría", "BASE HECHA",
         "Gemini (lenguaje sencillo) + AI Studio (botón Escuchar) + NotebookLM (consultar reglamentos reales sin inventos).",
         "Horarios de secretaría, teléfonos, normas de convivencia y trámites explicados en pasos cortos.",
         BLUE, BLUE_SOFT, BLUE_BDR),
        ("5. Guías y Rincón de Ayuda", "BASE HECHA · AMPLIAR AUDIO",
         "NotebookLM (infografías, guías paso a paso y locuciones) + AI Studio (voces claras) + Gemini Live (ejemplos cotidianos).",
         "Ayudas prácticas (móvil, trámites, salud digital, seguridad) pensadas para ver o escuchar sin leer mucho.",
         PURPLE, PURPLE_SOFT, PURPLE_BDR),
        ("6. Rincón de Juegos", "LOSETA LISTA · INTEGRAR",
         "Gemini Canvas (versiones de 1 jugador) + Antigravity (juegos en remoto con 6 Mesas MQTT: Ajedrez, Damas y nuevos del curso).",
         "Acceso directo a los juegos interactivos creados y probados por el grupo (sin obligar a instalar nada).",
         BLUE, BLUE_SOFT, BLUE_BDR),
        ("7. Radio, Postales y Vídeos", "LOSETA LISTA · FALTA FLOW",
         "NotebookLM (Radio del Centro MP3 / Audio Inmersivo) + Flow Music / Lyria 4 + Constructor Postal Musical MP4 + Flow Vídeo 15 s.",
         "Muestra visible de lo que fabrican los alumnos: programas cortos de audio, postales musicales y mini-documentales.",
         PINK, PINK_SOFT, PINK_BDR),
        ("Cabecera, Accesibilidad y Backend (05B)", "FASES 1-5 HECHAS",
         "Antigravity (HTML/CSS/JS autónomo + datos/web_data.json + sincronización Borrador -> Publicado y Modo Aula Limpia).",
         "Botones A-/A+, Alto Contraste, Modo TV para pantalla del vestíbulo y panel sencillo de administración (05B).",
         DARK, CARD_BG, CARD_BDR),
    ]

    for title, estado, herr, cont, acc, bg, bdr in losetas:
        y = pdf.draw_loseta(M, y, W, title, estado, herr, cont, acc, bg, bdr)
        y -= 7.5

    y -= 2
    y = pdf.draw_card(
        M, y, W,
        "Por qué seguimos este orden en clase (Cero agobios)",
        [
            ("1", "Primero dominamos cada herramienta por separado con ejercicios pequeños y divertidos (Gemini -> NotebookLM -> Google Flow -> Antigravity)."),
            ("2", "Solo cuando ya sabemos hacer un texto, una radio MP3, una foto/postal y un juego, los juntamos como piezas de Lego en las 7 losetas de esta web."),
            ("3", "Aviso de privacidad y seguridad: en clase trabajamos siempre con ejemplos ficticios o sin datos personales; el despliegue oficial requiere visto bueno del centro (ver doc. 06)."),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR, bullet=False
    )

    pdf.footer(FOOT)
    pdf.end_page()

    pdf.save(PDF_OUT)
    print(f"OK: {PDF_OUT}")


if __name__ == "__main__":
    build()
