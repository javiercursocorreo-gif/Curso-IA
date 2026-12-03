#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_info_010_roast_room.py
Genera la Ficha Didáctica Oficial en PDF (2 páginas Letter):
INFO-010: Roast Room — Consejo Crítico de 7 Expertos con Porcentajes y Consenso
"""

import os
import shutil
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

BASE_DIR = "/Users/externo/Library/Mobile Documents/com~apple~CloudDocs/PERSONAL/CLASES DE TECNOLOGÍA/CURSO-IA"
TARGET_DIR = os.path.join(
    BASE_DIR,
    "CLASES/EXPORTACION_FICHAS_CLASSROOM_PDF/15. [INFO] BLOQUE_15_INFOGRAFIAS_Y_NOVEDADES_IA/Lote_01_al_20"
)
SESION_08_DIR = os.path.join(
    BASE_DIR,
    "CLASES/EXPORTACION_FICHAS_CLASSROOM_PDF/100. [SESSIONS] TERNAS_LISTAS_PARA_CLASSROOM/08_Sesion"
)

PDF_INFO_NAME = "INFO-010_Roast_Room_Consejo_de_Expertos_IA.pdf"
PDF_SESION_NAME = "1. INFO-010_Roast_Room_Consejo_de_Expertos_IA.pdf"

PDF_PATH = os.path.join(TARGET_DIR, PDF_INFO_NAME)
PDF_SESION = os.path.join(SESION_08_DIR, PDF_SESION_NAME)


def box(elements, bg, border, w):
    t = Table([[elements]], colWidths=[w])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg)),
        ('BOX', (0, 0), (-1, -1), 1.0, colors.HexColor(border)),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    return t


def build_pdf():
    os.makedirs(TARGET_DIR, exist_ok=True)
    os.makedirs(SESION_08_DIR, exist_ok=True)

    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=26,
        bottomMargin=24
    )
    W = letter[0] - 72
    styles = getSampleStyleSheet()

    h_tag = ParagraphStyle('HTag', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.3, leading=11, textColor=colors.HexColor('#93C5FD'))
    h_title = ParagraphStyle('HTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=14.2, leading=17.5, textColor=colors.white)
    h_sub = ParagraphStyle('HSub', parent=styles['Normal'], fontName='Helvetica', fontSize=9.0, leading=12, textColor=colors.HexColor('#E2E8F0'))

    sec_title = ParagraphStyle('SecTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10.5, leading=13.5, textColor=colors.HexColor('#0F172A'), spaceBefore=5, spaceAfter=3)
    body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9.1, leading=12.6, textColor=colors.HexColor('#1E293B'))
    cell_s = ParagraphStyle('Cell', parent=styles['Normal'], fontName='Helvetica', fontSize=8.4, leading=11.4, textColor=colors.HexColor('#1E293B'))
    cell_b = ParagraphStyle('CellB', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11.4, textColor=colors.HexColor('#0F172A'))
    pct_bad = ParagraphStyle('PctB', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.0, leading=11.4, alignment=1, textColor=colors.HexColor('#B91C1C'))
    pct_mid = ParagraphStyle('PctM', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.0, leading=11.4, alignment=1, textColor=colors.HexColor('#B45309'))
    prompt_lbl = ParagraphStyle('PLbl', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.2, leading=12, textColor=colors.HexColor('#1D4ED8'))
    prompt_txt = ParagraphStyle('PTxt', parent=styles['Normal'], fontName='Helvetica', fontSize=8.9, leading=12.4, textColor=colors.HexColor('#0F172A'))

    story = []

    # CABECERA
    t_head = Table([[
        [
            Paragraph("INFO-010  |  SESIÓN 08  |  TOMA DE DECISIONES CRÍTICAS CON IA", h_tag),
            Paragraph("Roast Room: Tu Consejo de 7 Expertos con Porcentajes y Consenso", h_title),
            Paragraph("Cómo evitar que la IA te dé siempre la razón sometiendo tus decisiones a debate real entre expertos", h_sub)
        ]
    ]], colWidths=[W])
    t_head.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#0F172A')),
        ('TOPPADDING', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
    ]))
    story.append(t_head)
    story.append(Spacer(1, 6))

    # 1. QUÉ ES
    story.append(Paragraph("1. ¿Por qué usar «Roast Room» en lugar de preguntar normal a Gemini?", sec_title))
    story.append(Paragraph(
        "Si le preguntas a Gemini de forma normal <i>«¿Te parece buena idea esta inversión o compra?»</i>, la IA suele ser "
        "complaciente y darte la razón. Con la técnica <b>Roast Room</b>, le pides que reúna a <b>7 expertos reales con visiones opuestas</b> "
        "(inversores conservadores, fundadores tecnológicos, especialistas en riesgo) para que <b>critiquen tu idea sin piedad</b>, "
        "voten con un <b>porcentaje de aprobación (% OK)</b> y pacten una <b>conclusión final consensuada</b>.",
        body
    ))
    story.append(Spacer(1, 5))

    # 2. CASO REAL COMPLETO
    story.append(Paragraph("2. Ejemplo Realista Completo: Decisión de Ahorro Senior (60.000 €)", sec_title))
    caso_box = [
        Paragraph("<b>📌 Duda real planteada al Consejo:</b> <i>«Tengo 68 años, pensión cubierta y 60.000 € ahorrados. "
                  "En el banco me ofrecen meter 45.000 € de golpe en un fondo 100% tecnológico a 5 años y dejar solo "
                  "15.000 € en la cuenta corriente. ¿Qué hago?»</i>", body)
    ]
    story.append(box(caso_box, '#F8FAFC', '#64748B', W))
    story.append(Spacer(1, 5))

    # TABLA DE LOS 7 EXPERTOS CON % OK Y COMENTARIO
    rows = [
        [Paragraph("<b>Experto</b>", cell_b), Paragraph("<b>% OK</b>", cell_b), Paragraph("<b>Comentario crítico realista en la mesa de debate</b>", cell_b)],
        [Paragraph("<b>Warren Buffett</b><br/><i>Inversión en valor</i>", cell_s),
         Paragraph("35%", pct_bad),
         Paragraph("«A los 68 años la regla número 1 es no perder capital. Poner el 75% de tu colchón en un solo sector caro te deja sin margen de seguridad si cae un 35%.»", cell_s)],
        [Paragraph("<b>Alex Hormozi</b><br/><i>Riesgo / Retorno</i>", cell_s),
         Paragraph("30%", pct_bad),
         Paragraph("«Asimetría en contra: si el fondo sube un 30% tu vida apenas cambia; si baja un 40% justo cuando necesites liquidez, te genera un problema real.»", cell_s)],
        [Paragraph("<b>Gino Wickman</b><br/><i>Orden por cubos</i>", cell_s),
         Paragraph("40%", pct_bad),
         Paragraph("«Falta estructura: antes de invertir 1 euro en bolsa debes blindar tu cubo de tranquilidad a 3–5 años (mínimo 30.000 € seguros).»", cell_s)],
        [Paragraph("<b>Paul Graham</b><br/><i>Tecnología y ciclos</i>", cell_s),
         Paragraph("40%", pct_bad),
         Paragraph("«La tecnología cambia cada década. Entrar de golpe con casi todo tu ahorro en un solo sector es apostar al momento de mercado.»", cell_s)],
        [Paragraph("<b>Naval Ravikant</b><br/><i>Libertad y calma</i>", cell_s),
         Paragraph("45%", pct_mid),
         Paragraph("«Una inversión solo es buena si te deja dormir tranquilo. Mejor diversificar en todo el mundo y no depender de una sola industria.»", cell_s)],
        [Paragraph("<b>Jeff Bezos</b><br/><i>Largo plazo</i>", cell_s),
         Paragraph("55%", pct_mid),
         Paragraph("«El horizonte de 5 años es razonable para renta variable, pero 15.000 € de reserva única es demasiado justo ante un imprevisto médico o familiar.»", cell_s)],
        [Paragraph("<b>Elon Musk</b><br/><i>Crecimiento IA</i>", cell_s),
         Paragraph("65%", pct_mid),
         Paragraph("«La IA y la tecnología seguirán creciendo, pero incluso creyendo en ello conviene entrar poco a poco cada mes, nunca los 45.000 € en un solo día.»", cell_s)],
    ]
    t_exp = Table(rows, colWidths=[W * 0.22, W * 0.10, W * 0.68])
    t_exp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_exp)
    story.append(Spacer(1, 6))

    # CONCLUSIÓN CONSENSUADA
    cons_box = [
        Paragraph("🤝 <b>CONCLUSIÓN FINAL CONSENSUADA POR LOS 7 EXPERTOS (Media del Consejo: 44% OK ➔ NO en bloque / SÍ adaptado)</b>",
                  ParagraphStyle('CT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.4, textColor=colors.HexColor('#15803D'), spaceAfter=3)),
        Paragraph(
            "Todos coinciden en <b>no invertir 45.000 € de golpe en un único sector</b>. El consejo acuerda por consenso esta hoja de ruta:<br/>"
            "• <b>1) Blindar 30.000 €</b> en liquidez segura (cuenta remunerada o Letras del Tesoro) como colchón intocable.<br/>"
            "• <b>2) Invertir como máximo 20.000–25.000 €</b> en un fondo global muy diversificado (no solo tecnología) con bajas comisiones.<br/>"
            "• <b>3) Entrar de forma escalonada</b> en 6 a 12 meses para evitar el riesgo de comprar justo en un pico.",
            body
        )
    ]
    story.append(KeepTogether([box(cons_box, '#F0FDF4', '#16A34A', W)]))

    story.append(PageBreak())

    # PÁGINA 2: CÓMO USARLO EN GEMINI + PROMPT MAESTRO + PREGUNTAS
    story.append(Paragraph("3. Cómo lanzar tu propio Roast Room en Gemini (2 Pasos)", sec_title))
    story.append(Paragraph("• <b>Paso 1:</b> Entra en <link href='https://gemini.google.com' color='#0284C7'><u>gemini.google.com</u></link>, copia el prompt de abajo y sustituye el texto entre corchetes <b>[...]</b> por tu decisión real (comprar un coche, cambiar de seguro, hacer una reforma o invertir ahorros).", body))
    story.append(Paragraph("• <b>Paso 2:</b> Lee las críticas y porcentajes de los 7 expertos y responde en el chat a la conclusión consensuada si quieres ajustar algún dato.", body))
    story.append(Spacer(1, 6))

    prompt_box = [
        Paragraph("📋 PROMPT MAESTRO PARA COPIAR Y PEGAR EN GEMINI:", prompt_lbl),
        Spacer(1, 3),
        Paragraph(
            "<i>«Actúa como moderador de un Roast Room (consejo crítico de 7 expertos reales con mentalidades distintas: "
            "Warren Buffett, Jeff Bezos, Paul Graham, Alex Hormozi, Gino Wickman, Naval Ravikant y Elon Musk). "
            "No seas complaciente ni me des la razón por defecto.<br/><br/>"
            "Analizad esta decisión mía: <b>[ESCRIBE AQUÍ TU DECISIÓN, EJ: Comprar un coche híbrido nuevo de 32.000 € o seguir con el mío 4 años más]</b>.<br/><br/>"
            "Formato obligatorio de respuesta:<br/>"
            "1. Tabla con los 7 expertos: nombre, porcentaje de aprobación (0% a 100% OK) y su crítica directa en 2 líneas.<br/>"
            "2. Debate breve señalando los 2 riesgos ocultos más importantes.<br/>"
            "3. Conclusión final consensuada por todos con la media del % OK y 3 pasos concretos recomendados.»</i>",
            prompt_txt
        )
    ]
    story.append(KeepTogether([box(prompt_box, '#EFF6FF', '#2563EB', W), Spacer(1, 10)]))

    story.append(Paragraph("4. Tres preguntas de diálogo para el aula", sec_title))
    q_box = [
        Paragraph("1) ¿Cuál de los 7 expertos te ha parecido más prudente y por qué?", body),
        Paragraph("2) ¿Cambió tu decisión inicial al ver los porcentajes de aprobación y la conclusión consensuada?", body),
        Paragraph("3) ¿En qué decisión cotidiana (hogar, familia, viajes o compras) probarías hoy un Roast Room en casa?", body),
    ]
    story.append(KeepTogether([box(q_box, '#FFFBEB', '#D97706', W)]))

    doc.build(story)
    shutil.copyfile(PDF_PATH, PDF_SESION)
    print(f"OK: PDF generado en {PDF_PATH} y copiado a {PDF_SESION}")


if __name__ == "__main__":
    build_pdf()
