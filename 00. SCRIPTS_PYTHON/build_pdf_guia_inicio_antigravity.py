#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_guia_inicio_antigravity.py
Genera el documento 01 del Monográfico 6:
'01. GUIA_INSTALACION_Y_PRIMEROS_PASOS_ANTIGRAVITY.pdf'
Guía paso a paso autosuficiente para alumnos (Windows y Mac) siguiendo el modelo 01-02-03.
Incluye: descarga exacta en antigravity.google/download, apertura de carpeta sin proyectos,
icono de Antigravity abajo a la izquierda para abrir el Chat, ejemplo vivo modificando un fichero
existente, regla + New Chat y apartado técnico de Consola / Trabajo en Silencio para avanzados.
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
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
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
        topMargin=32,
        bottomMargin=42,
    )

    styles = getSampleStyleSheet()
    badge_style = ParagraphStyle(
        'Badge', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5,
        textColor=colors.HexColor('#0369A1'), spaceAfter=3
    )
    title_style = ParagraphStyle(
        'Title', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=17,
        leading=20, textColor=colors.HexColor('#0F172A'), spaceAfter=3
    )
    sub_style = ParagraphStyle(
        'Sub', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=9.6,
        leading=13, textColor=colors.HexColor('#475569'), spaceAfter=8
    )
    sec_style = ParagraphStyle(
        'Sec', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11.2,
        leading=14, textColor=colors.HexColor('#FFFFFF'), backColor=colors.HexColor('#0284C7'),
        borderPadding=(4, 8, 4, 8), spaceBefore=5, spaceAfter=6
    )
    h2_style = ParagraphStyle(
        'H2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10.2,
        leading=13.5, textColor=colors.HexColor('#0F172A'), spaceAfter=3
    )
    body_style = ParagraphStyle(
        'Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9.3,
        leading=13.2, textColor=colors.HexColor('#1E293B'), spaceAfter=3
    )
    bullet_style = ParagraphStyle(
        'Bullet', parent=styles['Normal'], fontName='Helvetica', fontSize=9.2,
        leading=13, textColor=colors.HexColor('#1E293B'), leftIndent=10, spaceAfter=2.5
    )
    warn_title = ParagraphStyle(
        'WarnT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5,
        leading=12.5, textColor=colors.HexColor('#B91C1C'), spaceAfter=2
    )
    ok_title = ParagraphStyle(
        'OkT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5,
        leading=12.5, textColor=colors.HexColor('#15803D'), spaceAfter=2
    )
    adv_title = ParagraphStyle(
        'AdvT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.8,
        leading=13, textColor=colors.HexColor('#6D28D9'), spaceAfter=3
    )

    story = []

    # CABECERA
    story.append(Paragraph("01 · EMPIEZA POR AQUÍ · GUÍA AUTOSUFICIENTE PARA ALUMNOS", badge_style))
    story.append(Paragraph("Instalación y Primeros Pasos con Google Antigravity IDE", title_style))
    story.append(Paragraph(
        "Cómo descargar Antigravity IDE, abrir tus carpetas con el Kit 02, hablar con la IA para modificar archivos "
        "y trabajar a dos velocidades (nivel inicial y nivel avanzado con consola).",
        sub_style
    ))

    # INTRODUCCIÓN AMABLE ANTES DEL PASO 1
    intro_box = [
        Paragraph("💡 <b>¿QUÉ ES GOOGLE ANTIGRAVITY Y POR QUÉ LO USAMOS?</b>", h2_style),
        Paragraph(
            "Cuando usas <b>Gemini en el navegador web</b>, la IA solo puede conversar contigo en una ventana: si quieres "
            "guardar un texto o una página web, tienes que copiarlo y pegarlo a mano. <b>Google Antigravity</b> da un paso más: "
            "es un programa que instalas en tu ordenador y que <b>trabaja directamente dentro de una carpeta tuya</b>. "
            "Tú le pides lo que necesitas en lenguaje normal y Antigravity lee tus documentos, crea archivos nuevos y modifica "
            "los existentes delante de tus ojos, respetando siempre las reglas que hay dentro de esa carpeta.",
            body_style
        )
    ]
    story.append(KeepTogether([box_card(intro_box, '#F8FAFC', '#94A3B8', page_w), Spacer(1, 6)]))

    # BLOQUE 1: DESCARGA E INSTALACIÓN
    story.append(Paragraph("1. DESDE QUÉ WEB DESCARGAR E INSTALAR ANTIGRAVITY IDE", sec_style))
    story.append(Paragraph(
        "Google Antigravity tiene una versión de escritorio sencilla (<i>Antigravity App</i>) y un entorno completo "
        "llamado <b>Antigravity IDE</b>. En clase trabajamos directamente con <b>Antigravity IDE</b> porque te deja ver "
        "tus carpetas a la izquierda y hablar con la IA a la derecha en la misma pantalla.",
        body_style
    ))
    story.append(Spacer(1, 3))

    pasos_web = [
        Paragraph("<b>Paso 1 · Entra en la web oficial y pulsa «Descargar»:</b> Haz clic en "
                  "<link href='https://antigravity.google/' color='#0284C7'><u>https://antigravity.google/</u></link>. "
                  "Verás dos botones: <i>«Abrir aplicación web»</i> y <b>«Descargar»</b>. "
                  "<b>NO uses «Abrir aplicación web»</b> (no puede leer ni guardar archivos en tu ordenador); "
                  "pulsa <b>«Descargar»</b> (o entra directo en "
                  "<link href='https://antigravity.google/download' color='#0284C7'><u>https://antigravity.google/download</u></link>).", body_style),
        Paragraph("<b>Paso 2 · Elige la descarga correcta y tu sistema (Windows o Mac):</b> En la página de descarga verás cuatro opciones:", body_style),
        Paragraph("• <b>Antigravity App</b> (escritorio sencillo).", bullet_style),
        Paragraph("• <b>Antigravity CLI</b> (solo texto).", bullet_style),
        Paragraph("• <b>Antigravity para IDEs / Antigravity IDE</b>.", bullet_style),
        Paragraph("• <b>Antigravity SDK</b>.", bullet_style),
        Paragraph("Selecciona tu sistema (<b>Windows</b> <code>.exe</code> o <b>Mac</b> <code>.dmg</code>) y descarga <b>Antigravity IDE</b> "
                  "(el instalador completo del IDE en la sección <i>Antigravity para IDEs</i>, no extensiones).", body_style),
        Spacer(1, 3),
        Paragraph("<b>Paso 3 · Instala y abre «Antigravity IDE»:</b>", body_style),
        Paragraph("• Ejecuta el instalador (en <b>Mac</b> arrástralo a <i>Aplicaciones</i>).", bullet_style),
        Paragraph("• En <b>Windows</b> sigue el asistente.", bullet_style),
        Paragraph("• Cuando abras el programa <b>Antigravity IDE</b>, pulsa en <b>Continuar con Google</b> e inicia sesión con tu cuenta habitual de Google / Gemini.", bullet_style),
    ]
    story.append(KeepTogether([box_card(pasos_web, '#F0F9FF', '#0284C7', page_w), Spacer(1, 5)]))

    aviso_cli = [
        Paragraph("⚠️ ¡CUIDADO! QUÉ NO DEBES DESCARGAR NI USAR", warn_title),
        Paragraph(
            "• <b>NO uses «Abrir aplicación web»</b> en la portada: no tiene acceso a tus carpetas del ordenador.<br/>"
            "• <b>NO descargues «Antigravity CLI» ni «Antigravity SDK»</b>: son herramientas técnicas para consola y programadores.<br/>"
            "• Si ves <b>«Antigravity App»</b>, esa es la versión básica de escritorio; en clase usamos directamente <b>Antigravity IDE</b>.",
            body_style
        )
    ]
    story.append(KeepTogether([box_card(aviso_cli, '#FEF2F2', '#DC2626', page_w), Spacer(1, 6)]))

    # BLOQUE 2: KIT DE CARPETAS 02 + ICONO DE ANTIGRAVITY EN EL IDE
    story.append(Paragraph("2. PREPARAR TUS CARPETAS (KIT 02) Y ABRIR EL CHAT EN EL IDE", sec_style))
    kit_steps = [
        Paragraph("<b>1) Descarga y descomprime tu espacio en Documentos:</b> Baja <code>MI_ESPACIO_ANTIGRAVITY.zip</code> "
                  "del mapa, muévelo a tu carpeta <b>Documentos</b> (o <code>C:\\</code>) y descomprímelo "
                  "(Windows: clic derecho ➔ <i>Extraer todo...</i> | Mac: doble clic). Ya trae dentro <code>AGENTS.md</code>, "
                  "<code>GEMINI.md</code> y la carpeta <code>MIS_PROYECTOS/</code>.", bullet_style),
        Paragraph("<b>2) Abre la carpeta completa (¡olvídate de «Proyectos»!):</b> En <b>Antigravity IDE</b> pulsa "
                  "<b>File &gt; Open Folder...</b> y elige la carpeta <b><code>MI_ESPACIO_ANTIGRAVITY</code></b> (<b>NO</b> abras "
                  "solo <code>MIS_PROYECTOS</code>, porque entonces no leerá las reglas). Trabajamos siempre abriendo esa carpeta.", bullet_style),
        Paragraph("<b>3) ¡MUY IMPORTANTE! Confía en la carpeta (Restricted Mode):</b> La primera vez que abras la carpeta nueva "
                  "saldrá arriba una barra azul que dice <i>«Restricted Mode... Trust this folder to enable all features»</i> "
                  "(y no verás el icono del Chat). Haz clic en <b>Manage</b> (a la derecha de esa barra azul) y pulsa "
                  "<b>Trust</b> (Confiar) para activar Antigravity.", bullet_style),
        Paragraph("<b>4) Abre el panel del Chat:</b> Una vez confiada la carpeta, pulsa el <b>icono de Antigravity</b> en la barra "
                  "izquierda (o arriba a la derecha, o pulsa <code>Cmd + L</code> en Mac / <code>Ctrl + L</code> en Windows) "
                  "para abrir el Chat donde hablarás con la IA.", bullet_style),
    ]
    story.append(KeepTogether([box_card(kit_steps, '#F0FDF4', '#16A34A', page_w), Spacer(1, 4)]))

    # SALTO DE PÁGINA
    story.append(PageBreak())

    # BLOQUE 3: EJEMPLO VIVO MODIFICANDO UN FICHERO + NEW CHAT
    story.append(Paragraph("3. TU PRIMER DÍA: PRACTICA CON LOS 8 EJERCICIOS DE FICHEROS EN PDF", sec_style))
    story.append(Paragraph(
        "Lo mejor de Antigravity IDE es que <b>crea, modifica y ordena tus archivos reales</b> delante de tus ojos. "
        "Dentro de la carpeta <code>MIS_PROYECTOS/</code> tienes el PDF <b><code>EJERCICIOS_MANEJO_FICHEROS_PROMPTS.pdf</code></b> "
        "con 8 prácticas guiadas paso a paso. Puedes empezar probando la primera en el Chat:",
        body_style
    ))

    prompt_ejemplo = [
        Paragraph("💬 <b>EJEMPLO PRÁCTICO PARA PROBAR EN CLASE (EJERCICIO 1 DEL PDF):</b>", ok_title),
        Paragraph(
            "<i>«Dentro de mi carpeta de proyectos, créame un documento PDF llamado receta_tortilla.pdf "
            "con la receta de la tortilla de patatas (título, ingredientes y pasos).»</i>",
            body_style
        ),
        Paragraph(
            "<b>Qué verás en pantalla:</b> Antigravity creará <code>receta_tortilla.pdf</code> dentro de <code>MIS_PROYECTOS/</code> "
            "sin pedirte confirmaciones ni sacar comandos de terminal. Haz clic en el PDF en tu barra izquierda o ábrelo con doble clic. "
            "Después sigue con los ejercicios 2 al 8 de tu PDF (modificar, copiar formato, borrar, renombrar, demo de <i>Submit</i> y demo de Terminal).",
            body_style
        )
    ]
    story.append(KeepTogether([box_card(prompt_ejemplo, '#F0FDF4', '#16A34A', page_w), Spacer(1, 6)]))

    regla_chat_nuevo = [
        Paragraph("🚀 CUÁNDO CAMBIAR DE CHAT (+ NEW CHAT) PARA IR SIEMPRE RÁPIDO", h2_style),
        Paragraph(
            "Cuando llevas muchas preguntas seguidas en un mismo chat, la conversación se llena de contexto y puede ir más lenta. "
            "<b>Cuando notes que el chat está bastante lleno, pulsa el botón <code>+ New Chat</code></b> arriba del panel del chat. "
            "No pierdes nada porque tus archivos están en la carpeta y las reglas siguen activas en <code>AGENTS.md</code> y <code>GEMINI.md</code>.",
            body_style
        ),
    ]
    story.append(KeepTogether([box_card(regla_chat_nuevo, '#EFF6FF', '#2563EB', page_w), Spacer(1, 7)]))

    # BLOQUE 4: ALUMNOS AVANZADOS (CONSOLA Y TRABAJO EN SILENCIO)
    story.append(Paragraph("4. PARA ALUMNOS AVANZADOS: LA CONSOLA EN EL MODO TRABAJO EN SILENCIO", sec_style))
    avanzados_box = [
        Paragraph("⚡ NIVEL TÉCNICO (QUÉ HACE LA CONSOLA BAJO EL CAPÓ)", adv_title),
        Paragraph(
            "Con <code>MI_ESPACIO_ANTIGRAVITY</code> activado (<code>AGENTS.md</code> + <code>GEMINI.md</code> + <code>.agents/skills/</code>), Antigravity funciona "
            "<b>siempre de forma obligatoria en modo Trabajo en Silencio y Cero-Submits</b> (no es opcional: nunca te pedirá "
            "confirmaciones manuales ni charla de relleno). Si tienes base técnica o informática, así es como aprovechas la consola:<br/>"
            "• <b>Ejecución obligatoria en Sandbox:</b> Antigravity ejecuta directamente sus lecturas, ediciones y comprobaciones "
            "dentro de tu carpeta sin detenerse.<br/>"
            "• <b>Terminal integrada del IDE (<code>Terminal &gt; New Terminal</code>):</b> Cuando un script o subida a GitHub requiere "
            "ejecución externa, Antigravity te entrega siempre al final un único bloque <code>[COMANDO XX]</code> correlativo para "
            "pegarlo en la consola y ejecutar compilaciones o <code>git push origin main</code> de forma desatendida.",
            body_style
        )
    ]
    story.append(KeepTogether([box_card(avanzados_box, '#F5F3FF', '#7C3AED', page_w), Spacer(1, 7)]))

    # BLOQUE 5: RESUMEN 01 - 02 - 03 (ACLARANDO QUE 03 ES SOLO INFORMATIVO)
    story.append(Paragraph("5. QUÉ ES CADA DOCUMENTO DEL MAPA (01 · 02 · 03)", sec_style))
    tabla_resumen = Table(
        [
            [Paragraph("<b>Documento</b>", body_style), Paragraph("<b>Para qué sirve</b>", body_style)],
            [Paragraph("<b>01. Esta Guía (PDF)</b>", body_style),
             Paragraph("Instalar Antigravity IDE, abrir tu carpeta, pulsar el icono del Chat, probar tu primer ejemplo y usar + New Chat.", body_style)],
            [Paragraph("<b>02. Kit de Carpetas (ZIP)</b>", body_style),
             Paragraph("Descomprimir en Documentos: ya trae <code>AGENTS.md</code>, <code>GEMINI.md</code>, ajustes y ficheros de prueba listos.", body_style)],
            [Paragraph("<b>03. Manual Completo (PDF/Web)</b>", body_style),
             Paragraph("<b>Solo a título informativo (no hay que aprenderlo ni configurarlo):</b> todo lo explicado ahí ya está implementado en <code>AGENTS.md</code> y <code>GEMINI.md</code> del Kit 02.", body_style)],
        ],
        colWidths=[page_w * 0.34, page_w * 0.66]
    )
    tabla_resumen.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F1F5F9')),
        ('GRID', (0, 0), (-1, -1), 0.6, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(tabla_resumen)
    story.append(Spacer(1, 6))

    checklist = [
        Paragraph("✅ <b>CHECKLIST RÁPIDO DE AUTOSUFICIENCIA:</b>", ok_title),
        Paragraph("[  ] Descargué <b>Antigravity IDE</b> desde <code>antigravity.google/download</code> (no aplicación web ni CLI).", bullet_style),
        Paragraph("[  ] Descomprimí el <b>Kit 02</b> en <i>Documentos</i> y abrí la carpeta con <b>File &gt; Open Folder...</b> (sin crear proyectos).", bullet_style),
        Paragraph("[  ] Pulsé el <b>icono de Antigravity abajo a la izquierda</b> para abrir el Chat y probé a editar <code>LEEME_INSTRUCCIONES.md</code>.", bullet_style),
        Paragraph("[  ] Sé pulsar <b>+ New Chat</b> cuando el chat actual se llena para que vuelva a ir rápido.", bullet_style),
    ]
    story.append(KeepTogether([box_card(checklist, '#F8FAFC', '#64748B', page_w)]))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"OK: PDF generado en {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
