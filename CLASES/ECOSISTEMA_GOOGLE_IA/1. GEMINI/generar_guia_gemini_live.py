#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_guia_gemini_live.py
Genera 'GUIA_GEMINI_LIVE_VOZ_CAMARA.pdf' (2 págs. A4, Python estándar nativo)
incorporando el CASO REAL PROBADO EN CASA: estrenar una lavadora nueva
guiado por voz y cámara en una conversación de ida y vuelta con Gemini Live.
"""

import os
import textwrap

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_OUT = os.path.join(OUT_DIR, "GUIA_GEMINI_LIVE_VOZ_CAMARA.pdf")

BLUE = (0.008, 0.518, 0.780)       # #0284C7
BLUE_SOFT = (0.941, 0.976, 1.000)  # #F0F9FF
BLUE_BDR = (0.490, 0.827, 0.988)   # #7DD3FC
GREEN = (0.086, 0.502, 0.239)      # #15803D
GREEN_SOFT = (0.941, 0.992, 0.957) # #F0FDF4
GREEN_BDR = (0.525, 0.937, 0.675)  # #86EFAC
AMBER = (0.706, 0.325, 0.035)      # #B45309
AMBER_SOFT = (1.000, 0.984, 0.922) # #FFFBEB
AMBER_BDR = (0.988, 0.827, 0.302)  # #FCD34D
RED = (0.725, 0.110, 0.110)        # #B91C1C
RED_SOFT = (0.996, 0.949, 0.949)   # #FEF2F2
RED_BDR = (0.988, 0.647, 0.647)    # #FCA5A5
DARK = (0.059, 0.090, 0.165)       # #0F172A
TEXT = (0.118, 0.161, 0.231)       # #1E293B
MUTED = (0.392, 0.455, 0.545)      # #64748B
CARD_BG = (0.973, 0.980, 0.988)    # #F8FAFC
CARD_BDR = (0.886, 0.910, 0.941)   # #E2E8F0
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

    def header(self, kicker, page_num, total_pages, title, subtitle, accent=BLUE):
        self.fill_rgb(DARK)
        self.rect(0, self.h - 74, self.w, 74, fill=True, stroke=False)
        self.fill_rgb(accent)
        self.rect(0, self.h - 78, self.w, 4, fill=True, stroke=False)
        self.text(36, self.h - 24, kicker, 7.8, "F2", (0.88, 0.90, 0.94))
        self.text(self.w - 92, self.h - 24, f"PÁG. {page_num} DE {total_pages}", 7.8, "F2", (0.75, 0.91, 0.99))
        self.text(36, self.h - 46, title, 15.0, "F2", WHITE)
        self.text(36, self.h - 62, subtitle, 8.6, "F1", (0.82, 0.86, 0.92))

    def footer(self, note):
        self.stroke_rgb(CARD_BDR)
        self.lw(0.6)
        self.line(36, 34, self.w - 36, 34)
        self.text(36, 22, note, 7.1, "F1", MUTED)

    def draw_card(self, x, y_top, w, title, items, accent=BLUE, bg=CARD_BG, border=CARD_BDR,
                  title_size=9.8, body_size=8.4, lead_h=11.6, pad=10, alert_style=False, bullet=True):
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

        box_h = pad + 16 + total_lines * lead_h + max(0, len(items) - 1) * 3.0 + pad - 2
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
            cy -= 3.0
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
    FOOT = "ECOSISTEMA GOOGLE IA · MAPA 1: GEMINI · GEMINI LIVE (VOZ + CÁMARA) · Actualizado 22/12/2026 con caso real de la lavadora"

    # PÁGINA 1: BASE DE GEMINI LIVE
    pdf.new_page()
    pdf.header(
        "ECOSISTEMA GOOGLE IA  |  MAPA 1: GEMINI  |  #11 NOVEDAD",
        1, 2,
        "Gemini Live: habla y enseña con la cámara",
        "Conversa de tú a tú desde el móvil, muestra objetos en directo y evita sus fallos",
        accent=BLUE
    )

    y = pdf.h - 94
    y = pdf.draw_card(
        M, y, W,
        "1. ¿Qué aporta Gemini Live (voz + cámara en tiempo real)?",
        [
            ("Conversación fluida con interrupciones", "Puedes cortar a Gemini a mitad de frase igual que a una persona, y cambia de tema al instante sin pulsar ningún botón."),
            ("Ve lo que enfocas con tu cámara", "Mientras hablas, puedes apuntar con el móvil a un electrodoméstico, una receta, una etiqueta o un cuadro de un museo y preguntarle qué ves."),
            ("Cuidado con los fallos reales", "Aunque parece muy humano, todavía puede equivocarse en números o decir que ha hecho un trámite cuando no lo ha completado. Revisa siempre lo importante."),
        ],
        accent=BLUE, bg=BLUE_SOFT, border=BLUE_BDR
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "2. Caso práctico paso a paso en el móvil (3 minutos)",
        [
            ("Paso 1", "Abre la app oficial de Google Gemini en tu móvil o iPad."),
            ("Paso 2", "Pulsa el icono de ondas con estrella (Gemini Live) abajo a la derecha."),
            ("Paso 3", "Para que vea lo que tienes delante, pulsa el botón de cámara y enfoca con calma (un panel de botones, una planta, una etiqueta o un libro)."),
            ("Paso 4", "Habla con normalidad y prueba a interrumpirle diciendo: 'Espera, explícame eso más despacio'."),
            ("Paso 5", "Al terminar, pulsa el botón de colgar/cerrar: toda la charla queda guardada por escrito en el chat por si quieres repasar un dato."),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR, bullet=False
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "3. Tres ideas útiles para probar hoy (prompts de voz)",
        [
            ("IDEA 1 · En la cocina o con un manual (con cámara)", "'Mira estos botones de mi microondas o lavadora. Dime cuál tengo que pulsar para un programa corto de 30 minutos y qué no debo tocar.'"),
            ("IDEA 2 · De viaje o en un museo (con cámara)", "'Enfoco esta placa / cuadro / monumento: cuéntame en 3 frases sencillas qué estoy viendo y una curiosidad interesante.'"),
            ("IDEA 3 · Practicar un idioma o llamada (solo voz)", "'Haz de recepcionista de un hotel en Lisboa y ayúdame a practicar en inglés sencillo cómo pedir una habitación tranquila con desayuno. Corrígeme con cariño.'"),
        ],
        accent=AMBER, bg=AMBER_SOFT, border=AMBER_BDR, bullet=False
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "Regla de seguridad",
        [
            ("", "No dictes ni enseñes por cámara contraseñas, tarjetas bancarias ni el DNI completo. Y si alguna vez Gemini dice 'ya te he hecho la reserva / enviado el correo', compruébalo siempre tú mismo."),
        ],
        accent=RED, bg=RED_SOFT, border=RED_BDR, alert_style=True
    )

    y -= 16
    pdf.text(M, y, "Referencia original: análisis <<Gemini Live Duplex 1 y Gemini Live 1>> - https://youtu.be/PExy8recYJM", 7.8, "F1", MUTED)

    pdf.footer(FOOT)
    pdf.end_page()

    # PÁGINA 2: CASO REAL PROBADO EN CASA (LAVADORA NUEVA)
    pdf.new_page()
    pdf.header(
        "ECOSISTEMA GOOGLE IA  |  MAPA 1: GEMINI  |  EXPERIENCIA REAL",
        2, 2,
        "4. Caso real: estrenar una lavadora nueva",
        "Experiencia real del curso: guiado por voz y cámara en una conversación de ida y vuelta",
        accent=GREEN
    )

    y = pdf.h - 94
    y = pdf.draw_card(
        M, y, W,
        "Lo que pasó en casa (sin abrir el manual en papel)",
        [
            ("Situación", "Se estrenó una lavadora nueva con un panel lleno de símbolos y programas desconocidos."),
            ("Cómo se hizo", "Se abrió Gemini Live en el móvil, se activó la cámara de vídeo y se apuntó directamente al panel de control de la lavadora."),
            ("La clave del éxito", "NO se preguntó todo de un tirón. Fue una conversación tranquila de ida y vuelta: Gemini iba viendo el panel, respondía por voz y guiaba el siguiente paso."),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "Secuencia real de preguntas (ida y vuelta por voz)",
        [
            ("Turno 1 · Programar", "'Te estoy enseñando el panel de mi lavadora nueva. ¿Cómo se programa y por dónde empiezo?'"),
            ("Turno 2 · Entender los programas", "'Explícame qué hace cada programa de esta ruleta/pantalla y cuál me conviene para ropa normal.'"),
            ("Turno 3 · Temperatura", "'¿Qué botón tengo que tocar aquí para cambiar la temperatura del agua?'"),
            ("Turno 4 · Centrifugado", "'¿Y para bajar o subir las revoluciones del centrifugado, cuál es?'"),
        ],
        accent=BLUE, bg=BLUE_SOFT, border=BLUE_BDR, bullet=False
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "Cómo repetirlo con cualquier electrodoméstico de TU casa",
        [
            ("Microondas y horno", "Entender símbolos raros de descongelado, grill o temporizador."),
            ("Lavavajillas", "Saber qué programa gasta menos y qué botón activa la media carga."),
            ("Aire acondicionado o termostato", "Programar horarios y temperatura sin pelearte con el mando."),
            ("Cafetera o televisión", "Descalcificación, ajustes básicos o volver al canal correcto si alguien desconfiguró el mando."),
        ],
        accent=AMBER, bg=AMBER_SOFT, border=AMBER_BDR
    )

    y -= 14
    y = pdf.draw_card(
        M, y, W,
        "3 consejos prácticos para que te funcione igual de bien",
        [
            ("Enfoca de frente y con buena luz", "Acércate lo justo para que se lean bien los iconos y letras del panel, manteniendo el móvil quieto un segundo."),
            ("Una pregunta corta cada vez", "Es mejor conversar en turnos cortos (como con una persona que tienes al lado) que soltar un discurso largo."),
            ("Repasa luego si hace falta", "Al colgar, toda la explicación queda escrita en el chat de Gemini para volver a mirarla cuando quieras."),
        ],
        accent=DARK, bg=CARD_BG, border=CARD_BDR
    )

    y -= 14
    pdf.fill_rgb(DARK)
    pdf.rect(M, y - 48, W, 48, fill=True, stroke=False)
    pdf.text(M + 14, y - 16, "PREGUNTAS RÁPIDAS PARA CLASE:", 8.4, "F2", (0.53, 0.94, 0.67))
    pdf.text(M + 14, y - 29, "1) ¿Qué aparato de casa te da más pereza configurar hoy?   2) ¿En qué ayuda más ir de ida y vuelta por voz?", 8.1, "F1", WHITE)
    pdf.text(M + 14, y - 41, "3) ¿Qué dato importante comprobarías siempre en el manual antes de darle al botón de Inicio?", 8.1, "F1", WHITE)

    pdf.footer(FOOT)
    pdf.end_page()
    pdf.save(PDF_OUT)
    print(f"OK: {PDF_OUT} ({os.path.getsize(PDF_OUT)} bytes, {len(pdf.pages)} págs.)")


if __name__ == "__main__":
    build()
