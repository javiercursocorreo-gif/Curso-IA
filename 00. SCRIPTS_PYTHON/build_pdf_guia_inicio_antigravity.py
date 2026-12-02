#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_guia_inicio_antigravity.py
Genera el documento 01 del Monográfico 6:
'01. GUIA_INSTALACION_Y_PRIMEROS_PASOS_ANTIGRAVITY.pdf'
Guía paso a paso autosuficiente para alumnos (Windows y Mac) siguiendo el modelo 01-02-03.
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

ROOT_DIR = "/Users/externo/Library/Mobile Documents/com~apple~CloudDocs/PERSONAL/CLASES DE TECNOLOGÍA"
MONO_DIR = os.path.join(ROOT_DIR, "CURSO-IA/CLASES/7. MAPA_GESTION_PROYECTO_CON_IA")
PDF_OUT = os.path.join(MONO_DIR, "01. GUIA_INSTALACION_Y_PRIMEROS_PASOS_ANTIGRAVITY.pdf")


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8.5)
        self.setFillColor(colors.HexColor("#64748B"))
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 32, A4[0] - 36, 32)
        self.drawString(36, 20, "Monográfico 6 · Guía 01: Instalación y Primeros Pasos en Google Antigravity IDE")
        self.drawRightString(A4[0] - 36, 20, f"Página {self._pageNumber} de {page_count}")
        self.restoreState()


def box_card(elements, bg_hex, border_hex, col_w):
    t = Table([[elements]], colWidths=[col_w])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
        ('BOX', (0, 0), (-1, -1), 1.2, colors.HexColor(border_hex)),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    return t


def build_pdf():
    os.makedirs(MONO_DIR, exist_ok=True)
    margin = 36
    page_w = A4[0] - 2 * margin

    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=36,
        bottomMargin=44,
    )

    styles = getSampleStyleSheet()
    badge_style = ParagraphStyle(
        'Badge', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5,
        textColor=colors.HexColor('#0369A1'), spaceAfter=4
    )
    title_style = ParagraphStyle(
        'Title', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=17.5,
        leading=21, textColor=colors.HexColor('#0F172A'), spaceAfter=4
    )
    sub_style = ParagraphStyle(
        'Sub', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=10,
        leading=13.5, textColor=colors.HexColor('#475569'), spaceAfter=10
    )
    sec_style = ParagraphStyle(
        'Sec', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12,
        leading=15, textColor=colors.HexColor('#FFFFFF'), backColor=colors.HexColor('#0284C7'),
        borderPadding=(5, 8, 5, 8), spaceBefore=6, spaceAfter=8
    )
    h2_style = ParagraphStyle(
        'H2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10.5,
        leading=14, textColor=colors.HexColor('#0F172A'), spaceAfter=4
    )
    body_style = ParagraphStyle(
        'Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9.6,
        leading=13.8, textColor=colors.HexColor('#1E293B'), spaceAfter=4
    )
    bullet_style = ParagraphStyle(
        'Bullet', parent=styles['Normal'], fontName='Helvetica', fontSize=9.5,
        leading=13.5, textColor=colors.HexColor('#1E293B'), leftIndent=12, spaceAfter=3
    )
    warn_title = ParagraphStyle(
        'WarnT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.8,
        leading=13, textColor=colors.HexColor('#B91C1C'), spaceAfter=3
    )
    ok_title = ParagraphStyle(
        'OkT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.8,
        leading=13, textColor=colors.HexColor('#15803D'), spaceAfter=3
    )

    story = []

    # CABECERA
    story.append(Paragraph("01 · EMPIEZA POR AQUÍ · GUÍA AUTOSUFICIENTE PARA ALUMNOS", badge_style))
    story.append(Paragraph("Instalación y Primeros Pasos con Google Antigravity IDE", title_style))
    story.append(Paragraph(
        "Cómo descargar Antigravity IDE, preparar tus carpetas con el Kit 02 y trabajar de forma rápida "
        "y sin complicaciones en tu ordenador (Windows o Mac).",
        sub_style
    ))

    # BLOQUE 1: DESCARGA E INSTALACIÓN
    story.append(Paragraph("1. DESDE QUÉ WEB DESCARGAR E INSTALAR ANTIGRAVITY IDE", sec_style))
    story.append(Paragraph(
        "Google Antigravity tiene una versión de escritorio sencilla (Desktop) y un entorno completo llamado "
        "<b>Antigravity IDE</b>. Aunque se puede empezar probando Desktop, <b>en clase y en tu día a día "
        "trabajaremos siempre directamente con Antigravity IDE</b>, porque te permite ver tus carpetas a la "
        "izquierda y hablar con la IA a la derecha en la misma pantalla.",
        body_style
    ))
    story.append(Spacer(1, 4))

    pasos_web = [
        Paragraph("<b>Paso 1 · Entra en la web oficial y pulsa «Descargar»:</b> Haz clic en "
                  "<link href='https://antigravity.google/' color='#0284C7'><u>https://antigravity.google/</u></link>. "
                  "Verás dos botones: <i>«Abrir aplicación web»</i> y <b>«Descargar»</b>. "
                  "<b>NO uses «Abrir aplicación web»</b> (no puede leer ni guardar archivos en tu ordenador); "
                  "pulsa <b>«Descargar»</b> (o entra directo en "
                  "<link href='https://antigravity.google/download' color='#0284C7'><u>https://antigravity.google/download</u></link>).", body_style),
        Paragraph("<b>Paso 2 · Elige la descarga correcta y tu sistema (Windows o Mac):</b> En la página de descarga "
                  "verás cuatro opciones: <b>Antigravity App</b> (escritorio sencillo), <b>Antigravity CLI</b> (solo texto), "
                  "<b>Antigravity para IDEs / Antigravity IDE</b> y <b>Antigravity SDK</b>. "
                  "Selecciona tu sistema operativo (<b>Windows</b> <code>.exe</code> o <b>Mac</b> <code>.dmg</code>) y descarga "
                  "<b>Antigravity IDE</b> (en la sección <i>Antigravity para IDEs</i>, el instalador completo del IDE, no extensiones).", bullet_style),
        Paragraph("<b>Paso 3 · Instala y abre «Antigravity IDE»:</b> Ejecuta el instalador (en Mac arrástralo a <i>Aplicaciones</i>; "
                  "en Windows sigue el asistente). Cuando abras el programa <b>Antigravity IDE</b>, pulsa en "
                  "<b>Continuar con Google</b> e inicia sesión con tu cuenta habitual de Google / Gemini.", bullet_style),
    ]
    story.append(KeepTogether([box_card(pasos_web, '#F0F9FF', '#0284C7', page_w), Spacer(1, 6)]))

    aviso_cli = [
        Paragraph("⚠️ ¡CUIDADO! QUÉ NO DEBES DESCARGAR NI USAR", warn_title),
        Paragraph(
            "• <b>NO uses «Abrir aplicación web»</b> en la portada: no tiene acceso a tus carpetas del ordenador.<br/>"
            "• <b>NO descargues «Antigravity CLI» ni «Antigravity SDK»</b>: son herramientas técnicas para consola y programadores.<br/>"
            "• Si ves <b>«Antigravity App»</b>, esa es la versión básica de escritorio; en clase usamos directamente <b>Antigravity IDE</b>.",
            body_style
        )
    ]
    story.append(KeepTogether([box_card(aviso_cli, '#FEF2F2', '#DC2626', page_w), Spacer(1, 8)]))

    # BLOQUE 2: KIT DE CARPETAS 02
    story.append(Paragraph("2. PREPARAR TUS CARPETAS EN 1 CLIC (USANDO EL KIT 02)", sec_style))
    story.append(Paragraph(
        "No hace falta crear archivos ni escribir comandos técnicos. Descarga el archivo <b>02. Kit de Carpetas "
        "(<code>WORKSPACE-ANTIGRAVITY-PLANTILLA.zip</code>)</b> desde el mapa de clase y sigue estos 3 pasos:",
        body_style
    ))
    story.append(Spacer(1, 4))

    kit_steps = [
        Paragraph("<b>1) Copia y descomprime en Documentos:</b> Mueve el archivo <code>.zip</code> a tu carpeta "
                  "<b>Documentos</b> (o <code>C:\\</code> en Windows). En Windows haz clic derecho ➔ <i>Extraer todo...</i>; "
                  "en Mac haz doble clic sobre el archivo.", bullet_style),
        Paragraph("<b>2) Abre la carpeta en Antigravity IDE:</b> Abre el programa <b>Antigravity IDE</b>, ve al menú "
                  "superior <b>File &gt; Open Folder...</b> (Abrir Carpeta) y elige la carpeta descomprimida.", bullet_style),
        Paragraph("<b>3) ¡Sin crear proyectos!</b> En la barra izquierda verás tus archivos directamente. "
                  "<b>No hace falta crear ningún «Proyecto» en el panel izquierdo:</b> trabajamos siempre abriendo "
                  "directamente la carpeta donde están nuestros documentos.", bullet_style),
    ]
    story.append(KeepTogether([box_card(kit_steps, '#F0FDF4', '#16A34A', page_w), Spacer(1, 6)]))

    # SALTO DE PÁGINA PARA MANTENER LIMPIEZA VISUAL
    story.append(PageBreak())

    # BLOQUE 3: FLUJO DE TRABAJO DIARIO Y CHATS NUEVOS
    story.append(Paragraph("3. TU PRIMER DÍA DE USO: CÓMO TRABAJAR RÁPIDO Y SIN ATASCOS", sec_style))
    story.append(Paragraph(
        "Una vez abierta tu carpeta en Antigravity IDE, ya tienes todo preconfigurado gracias al archivo "
        "<code>AGENTS.md</code> que venía dentro del Kit 02. Para empezar, escribe en el chat de la derecha:",
        body_style
    ))

    prompt_ejemplo = [
        Paragraph("💬 <b>PRIMERA PRUEBA RECOMENDADA EN EL CHAT:</b>", ok_title),
        Paragraph(
            "<i>«Lee el archivo LEEME_INSTRUCCIONES.md de esta carpeta y créame una página web sencilla llamada "
            "hola.html con un saludo grande y un botón que cambie el color de fondo.»</i>",
            body_style
        ),
        Paragraph(
            "Verás que Antigravity crea el archivo en tu carpeta automáticamente y sin pedirte confirmaciones constantes. "
            "Luego solo tienes que hacer doble clic en <code>hola.html</code> para verlo en tu navegador.",
            body_style
        )
    ]
    story.append(KeepTogether([box_card(prompt_ejemplo, '#F0FDF4', '#16A34A', page_w), Spacer(1, 8)]))

    regla_chat_nuevo = [
        Paragraph("🚀 TRUCO CLAVE DE VELOCIDAD: USA CHATS NUEVOS (+ NEW CHAT)", h2_style),
        Paragraph(
            "A medida que hablas mucho rato en un mismo chat, la conversación se llena de texto y el programa puede "
            "volverse más lento o empezar a despistarse. <b>Cuando notes que un chat ya está bastante lleno:</b>",
            body_style
        ),
        Paragraph("• Pulsa el botón <b>+ New Chat</b> (Nuevo Chat) en la parte superior del panel derecho.", bullet_style),
        Paragraph("• <b>No pierdes nada:</b> todos tus archivos están guardados en tu carpeta y las reglas siguen intactas "
                  "en <code>AGENTS.md</code>.", bullet_style),
        Paragraph("• El chat nuevo arrancará limpio, ligero y responderá mucho más rápido.", bullet_style),
    ]
    story.append(KeepTogether([box_card(regla_chat_nuevo, '#EFF6FF', '#2563EB', page_w), Spacer(1, 10)]))

    # BLOQUE 4: RESUMEN 01 - 02 - 03 Y CHECKLIST
    story.append(Paragraph("4. RESUMEN DE LOS 3 DOCUMENTOS Y CHECKLIST DE VERIFICACIÓN", sec_style))
    tabla_resumen = Table(
        [
            [Paragraph("<b>Recurso</b>", body_style), Paragraph("<b>Para qué sirve</b>", body_style)],
            [Paragraph("<b>01. Esta Guía (PDF)</b>", body_style),
             Paragraph("Instalar Antigravity IDE desde cero, abrir tu carpeta sin crear proyectos y usar chats nuevos.", body_style)],
            [Paragraph("<b>02. Kit de Carpetas (ZIP)</b>", body_style),
             Paragraph("Descomprimir en Documentos y tener la carpeta de ejemplo lista en 1 clic.", body_style)],
            [Paragraph("<b>03. Arquitectura Maestra (PDF/Web)</b>", body_style),
             Paragraph("Manual completo de referencia con todas las reglas avanzadas de gobernanza y seguridad.", body_style)],
        ],
        colWidths=[page_w * 0.34, page_w * 0.66]
    )
    tabla_resumen.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F1F5F9')),
        ('GRID', (0, 0), (-1, -1), 0.6, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(tabla_resumen)
    story.append(Spacer(1, 10))

    checklist = [
        Paragraph("✅ <b>CHECKLIST DE AUTOSUFICIENCIA EN CASA:</b>", ok_title),
        Paragraph("[  ] He instalado <b>Antigravity IDE</b> desde <code>https://antigravity.google/</code> (no CLI ni Desktop).", bullet_style),
        Paragraph("[  ] He descargado y descomprimido el <b>Kit 02 (.zip)</b> en mi carpeta <i>Documentos</i>.", bullet_style),
        Paragraph("[  ] He abierto la carpeta con <b>File &gt; Open Folder...</b> (sin crear proyectos a la izquierda).", bullet_style),
        Paragraph("[  ] Sé pulsar <b>+ New Chat</b> cuando un chat se llena para que vuelva a ir rápido.", bullet_style),
    ]
    story.append(KeepTogether([box_card(checklist, '#F8FAFC', '#64748B', page_w)]))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"OK: PDF generado en {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
