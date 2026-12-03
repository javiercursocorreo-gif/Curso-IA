#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_info_011_comparativa_ias.py
Genera la Ficha Infográfica Oficial en PDF (2 páginas Letter):
INFO-011: Infografía y Comparativa de las Principales IAs Actuales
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
SESION_09_DIR = os.path.join(
    BASE_DIR,
    "CLASES/EXPORTACION_FICHAS_CLASSROOM_PDF/100. [SESSIONS] TERNAS_LISTAS_PARA_CLASSROOM/09_Sesion"
)

PDF_INFO_NAME = "INFO-011_Comparativa_Principales_IAs_2026.pdf"
PDF_SESION_NAME = "1. INFO-011_Comparativa_Principales_IAs_2026.pdf"

PDF_PATH = os.path.join(TARGET_DIR, PDF_INFO_NAME)
PDF_SESION = os.path.join(SESION_09_DIR, PDF_SESION_NAME)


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
    os.makedirs(SESION_09_DIR, exist_ok=True)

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
    cell_s = ParagraphStyle('Cell', parent=styles['Normal'], fontName='Helvetica', fontSize=8.3, leading=11.3, textColor=colors.HexColor('#1E293B'))
    cell_b = ParagraphStyle('CellB', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11.3, textColor=colors.HexColor('#0F172A'))
    card_t = ParagraphStyle('CardT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=12.5, textColor=colors.HexColor('#0F172A'), spaceAfter=2)
    prompt_lbl = ParagraphStyle('PLbl', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.2, leading=12, textColor=colors.HexColor('#1D4ED8'))
    prompt_txt = ParagraphStyle('PTxt', parent=styles['Normal'], fontName='Helvetica', fontSize=8.9, leading=12.4, textColor=colors.HexColor('#0F172A'))

    story = []

    # CABECERA
    t_head = Table([[
        [
            Paragraph("INFO-011  |  SESIÓN 09  |  GUÍA VISUAL DEL ECOSISTEMA DE INTELIGENCIA ARTIFICIAL", h_tag),
            Paragraph("Infografía y Comparativa de las Principales IAs Actuales", h_title),
            Paragraph("Qué hace mejor cada Inteligencia Artificial, cuánto cuesta y cuál elegir según lo que necesites en tu día a día", h_sub)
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

    # 1. MAPA DE LAS 6 PRINCIPALES IAs (INFOGRAFÍA EN TARJETAS 2x3)
    story.append(Paragraph("1. Las 6 Grandes Inteligencias Artificiales de Hoy (De un Vistazo)", sec_title))

    def ai_card(title, badge, desc, price, bg, border):
        t = Table([[
            [
                Paragraph(f"<b>{title}</b>  <font size='7.8' color='#475569'>[{badge}]</font>", card_t),
                Paragraph(desc, cell_s),
                Spacer(1, 3),
                Paragraph(f"<b>Precio:</b> {price}", cell_s),
            ]
        ]], colWidths=[(W - 10) / 2])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg)),
            ('BOX', (0, 0), (-1, -1), 0.9, colors.HexColor(border)),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ]))
        return t

    grid_ias = Table([
        [
            ai_card("1. Google Gemini", "Ecosistema Google",
                    "La más conectada con tu vida diaria: Gmail, Google Maps, YouTube, NotebookLM, Canvas interactivo y Google Flow (vídeo/música).",
                    "Gratis · Plus 4,99 €/mes · Pro 21,99 €/mes", "#EFF6FF", "#3B82F6"),
            ai_card("2. ChatGPT (OpenAI)", "Todoterreno y Voz",
                    "La pionera y más conocida. Destaca en conversación por voz muy natural, creación de imágenes, análisis de archivos y uso general.",
                    "Gratis · Go/Plus (según plan)", "#F0FDF4", "#16A34A"),
        ],
        [
            ai_card("3. Claude (Anthropic)", "Redacción y Documentos",
                    "La mejor redactando en español natural sin sonar a robot. Excelente para leer PDFs largos, resumir contratos y cuidar el matiz.",
                    "Gratis (con límite) · Pro ~20 €/mes", "#FFFBEB", "#D97706"),
            ai_card("4. Perplexity", "Buscador con Fuentes",
                    "Funciona como un Google mejorado: responde con datos actuales de internet y añade siempre los enlaces de cada fuente para comprobar.",
                    "Gratis muy completo · Pro ~20 €/mes", "#ECFEFF", "#0891B2"),
        ],
        [
            ai_card("5. Microsoft Copilot", "Oficina Word y Excel",
                    "Integrada dentro de Windows, Word, Excel, PowerPoint y Outlook. Ideal si trabajas mucho con documentos de Microsoft Office.",
                    "Gratis en web · Pro integrado en Office", "#F5F3FF", "#7C3AED"),
            ai_card("6. DeepSeek / Grok", "Alternativas Rápidas",
                    "DeepSeek ofrece razonamiento paso a paso gratis; Grok (de X) destaca en noticias al minuto y actualidad en redes.",
                    "Gratis (DeepSeek) · X Premium (Grok)", "#F8FAFC", "#64748B"),
        ]
    ], colWidths=[(W - 6) / 2, (W - 6) / 2])
    grid_ias.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 2),
        ('RIGHTPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(grid_ias)
    story.append(Spacer(1, 6))

    # 2. TABLA COMPARATIVA POR USO COTIDIANO
    story.append(Paragraph("2. Tabla Comparativa Rápida: ¿Cuál elijo según lo que quiero hacer?", sec_title))
    comp_rows = [
        [Paragraph("<b>Tarea o Necesidad</b>", cell_b), Paragraph("<b>Mejor Opción</b>", cell_b), Paragraph("<b>Por qué destaca frente al resto</b>", cell_b)],
        [Paragraph("Uso completo del curso, Gmail, Maps, Canvas y vídeos/música", cell_s),
         Paragraph("<b>Google Gemini</b>", cell_b),
         Paragraph("Todo en tu misma cuenta de Google + apps visuales directas sin código.", cell_s)],
        [Paragraph("Buscar noticias de hoy, precios o datos médicos con fuentes", cell_s),
         Paragraph("<b>Perplexity</b>", cell_b),
         Paragraph("Cita cada dato con enlaces reales para evitar invenciones.", cell_s)],
        [Paragraph("Escribir una carta personal, biografía o revisar un contrato", cell_s),
         Paragraph("<b>Claude</b>", cell_b),
         Paragraph("Tono humano muy cuidado y gran memoria para documentos largos.", cell_s)],
        [Paragraph("Charlar por voz fluida o generar ideas rápidas de todo tipo", cell_s),
         Paragraph("<b>ChatGPT</b>", cell_b),
         Paragraph("Voz conversacional muy ágil y gran variedad de funciones.", cell_s)],
        [Paragraph("Resumir correos en Outlook o hacer fórmulas en Excel/Word", cell_s),
         Paragraph("<b>Microsoft Copilot</b>", cell_b),
         Paragraph("Vive dentro de las propias ventanas de Office y Windows.", cell_s)],
    ]
    t_comp = Table(comp_rows, colWidths=[W * 0.36, W * 0.20, W * 0.44])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_comp)

    story.append(PageBreak())

    # PÁGINA 2: REGLA DE ORO PARA ELEGIR + PROMPT COMPARATIVO + PREGUNTAS
    story.append(Paragraph("3. Regla de Oro: ¿Hace falta pagar varias IAs a la vez?", sec_title))
    regla_box = [
        Paragraph(
            "<b>No hace falta pagar varias suscripciones.</b> Para el 90% de los usuarios basta con usar las versiones "
            "<b>gratuitas</b> combinadas según la tarea (por ejemplo: <b>Gemini</b> para el día a día, <b>Perplexity</b> cuando "
            "quieras buscar en internet con fuentes y <b>Claude</b> para redactar un texto importante).<br/>"
            "• Si decides pagar una sola cuota mensual: en España <b>Gemini Plus (4,99 €/mes)</b> cubre de sobra un uso cotidiano, "
            "y <b>Gemini Pro (21,99 €/mes)</b> solo compensa si generas muchos vídeos en Flow o usas Antigravity a diario.",
            body
        )
    ]
    story.append(KeepTogether([box(regla_box, '#F0FDF4', '#16A34A', W), Spacer(1, 8)]))

    story.append(Paragraph("4. Prueba Práctica en Clase: Pide a Dos IAs la Misma Pregunta", sec_title))
    prompt_box = [
        Paragraph("📋 PROMPT PARA PROBAR EN GEMINI Y EN PERPLEXITY (O CLAUDE) Y COMPARAR:", prompt_lbl),
        Spacer(1, 3),
        Paragraph(
            "<i>«Explícame de forma clara y en 5 puntos qué diferencias reales hay entre la Tarifa Regulada de la Luz (PVPC) "
            "y el Mercado Libre en España hoy, y dime en qué casos concretos me conviene cada una si vivo solo o en pareja.»</i>",
            prompt_txt
        )
    ]
    story.append(KeepTogether([box(prompt_box, '#EFF6FF', '#2563EB', W), Spacer(1, 10)]))

    story.append(Paragraph("5. Tres preguntas de diálogo para el aula", sec_title))
    q_box = [
        Paragraph("1) ¿Cuál de las 6 IAs te resulta más útil fuera de clase (Perplexity para noticias, Claude para cartas, Gemini para el móvil)?", body),
        Paragraph("2) Al hacer la misma pregunta a dos IAs distintas, ¿cuál te dio fuentes más claras y fáciles de comprobar?", body),
        Paragraph("3) ¿Por qué es buena costumbre contrastar una respuesta importante en una segunda IA antes de tomar una decisión?", body),
    ]
    story.append(KeepTogether([box(q_box, '#FFFBEB', '#D97706', W)]))

    doc.build(story)
    shutil.copyfile(PDF_PATH, PDF_SESION)
    print(f"OK: PDF generado en {PDF_PATH} y copiado a {PDF_SESION}")


if __name__ == "__main__":
    build_pdf()
