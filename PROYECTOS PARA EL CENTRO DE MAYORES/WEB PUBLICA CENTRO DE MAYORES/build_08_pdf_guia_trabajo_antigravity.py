# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_OUT = os.path.join(BASE_DIR, "08_GUIA_DE_TRABAJO_WEB_MAYORES_CON_ANTIGRAVITY.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Guía de Trabajo de la Web de Mayores con Antigravity",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_amber = colors.HexColor('#B45309')
    c_red = colors.HexColor('#B91C1C')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=17.5, leading=21.5, textColor=c_navy, spaceAfter=5, alignment=0
    )
    subtitle_style = ParagraphStyle(
        'SubMain', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.6, leading=13.5, textColor=c_muted, spaceAfter=8
    )
    sec_title_style = ParagraphStyle(
        'SecTitle', parent=styles['Heading1'], fontName='Helvetica-Bold',
        fontSize=13.8, leading=17.2, textColor=c_navy, spaceAfter=2
    )
    sec_sub_style = ParagraphStyle(
        'SecSub', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.7, leading=11.8, textColor=c_slate, spaceAfter=0
    )
    h2_style = ParagraphStyle(
        'H2Custom', parent=styles['Heading2'], fontName='Helvetica-Bold',
        fontSize=10.8, leading=14.2, textColor=c_blue, spaceBefore=7, spaceAfter=3
    )
    body_style = ParagraphStyle(
        'BodyCustom', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.4, leading=13, textColor=c_slate, spaceAfter=4.5
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=3.2
    )
    box_title_style = ParagraphStyle(
        'BoxTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=9.8, leading=13, textColor=c_navy, spaceAfter=2.5
    )
    t_head = ParagraphStyle(
        'TH', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.6, leading=11.4, textColor=colors.white
    )
    t_cell = ParagraphStyle(
        'TC', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.5, leading=11.8, textColor=c_slate
    )
    t_cell_b = ParagraphStyle(
        'TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.5, leading=11.8, textColor=c_navy
    )

    def make_section_banner(number_title, subtitle_text, bg_hex='#EFF6FF', border_hex='#1D4ED8'):
        content = [
            Paragraph(number_title, sec_title_style),
            Paragraph(subtitle_text, sec_sub_style),
        ]
        tbl = Table([[content]], colWidths=[CONTENT_WIDTH])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ('LINEBEFORE', (0, 0), (0, -1), 4.5, colors.HexColor(border_hex)),
            ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('LEFTPADDING', (0, 0), (-1, -1), 11),
            ('RIGHTPADDING', (0, 0), (-1, -1), 11),
        ]))
        return tbl

    def make_callout(title_text, body_html, bg_hex='#F8FAFC', border_hex='#2563EB'):
        content = [
            Paragraph(title_text, box_title_style),
            Paragraph(body_html, body_style),
        ]
        tbl = Table([[content]], colWidths=[CONTENT_WIDTH])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ('LINEBEFORE', (0, 0), (0, -1), 3.5, colors.HexColor(border_hex)),
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        return KeepTogether(tbl)

    def styled_table(data, col_widths, header_color=c_navy):
        tbl = Table(data, colWidths=col_widths)
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), header_color),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
            ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#94A3B8')),
            ('INNERGRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 5),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
            ('LEFTPADDING', (0, 0), (-1, -1), 6.5),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6.5),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        return tbl

    story = []

    # =========================================================================
    # PORTADA / FLUJO DE TRABAJO MODULAR
    # =========================================================================
    story.append(Paragraph("Guía de Trabajo de la Web de Mayores con Antigravity", title_style))
    story.append(Paragraph(
        "<b>Manual Práctico para Constructores: Flujo Modular, Elección de Modelos y Gestión de Cuota</b><br/>"
        "Cómo trabajamos paso a paso desde el formulario de requisitos en clase hasta tu módulo HTML autónomo, "
        "y cómo usar <b>Antigravity</b> sin agotar la cuota gratuita semanal.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_blue, spaceBefore=0, spaceAfter=8))

    story.append(make_callout(
        "🧩 Idea Principal: Módulos HTML Autónomos (Cero Conflictos)",
        "Cada módulo nuevo de la Web del Centro de Mayores (<i>Excursiones, Talleres, Cafetería, Inscripciones, etc.</i>) "
        "funciona como un <b>archivo HTML independiente</b> dentro de su propia carpeta. Así puedes construir tu módulo completo "
        "en casa con Antigravity sin romper el trabajo de nadie, y el profesor los suma todos en la web final.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Tu Flujo de Trabajo en 5 Pasos Claros", h2_style))
    flujo_data = [
        [Paragraph("Paso", t_head), Paragraph("Dónde / Quién", t_head), Paragraph("Qué se hace exactamente", t_head)],
        [Paragraph("<b>1. Requisitos</b>", t_cell_b), Paragraph("Clase (Todos)", t_cell), Paragraph("Se debaten por grupos los requisitos de cada sección usando los cuestionarios guiados.", t_cell)],
        [Paragraph("<b>2. Maqueta y Encargo</b>", t_cell_b), Paragraph("Clase (Profesor)", t_cell), Paragraph("El profesor marca lo dictado, muestra la maqueta en vivo y te entrega la ficha de requisitos de tu módulo (Classroom / GitHub).", t_cell)],
        [Paragraph("<b>3. Construcción</b>", t_cell_b), Paragraph("Casa (Tú con Antigravity)", t_cell), Paragraph("Generas <b>un único HTML autónomo</b> en tu carpeta asignada (<code>modulos/tu_modulo/index.html</code>) y lo subes a GitHub.", t_cell)],
        [Paragraph("<b>4. Integración</b>", t_cell_b), Paragraph("Profesor", t_cell), Paragraph("El profesor recoge los módulos HTML de cada alumno, los armoniza y los suma en el portal común de GitHub Pages.", t_cell)],
        [Paragraph("<b>5. Datos y Pruebas</b>", t_cell_b), Paragraph("Clase (Todos)", t_cell), Paragraph("Volvéis a clase a cargar datos reales y probar la web terminada en móvil, tablet y ordenador.", t_cell)],
    ]
    story.append(styled_table(flujo_data, [95, 115, 305.27], c_navy))

    # =========================================================================
    # SECCIÓN 1: ELECCIÓN DE MODELO Y CUOTA GRATUITA EN ANTIGRAVITY
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. Elección de Modelo y Cuota Gratuita en Antigravity",
        "Qué botón elegir abajo en el chat para que tu cuota semanal rinda al máximo sin pagar plan Pro.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "En la cuenta gratuita de Antigravity, los demás modelos (<i>Neon, Carbon, Claude, Orchestrator</i>) aparecen bloqueados o son de pago, "
        "y tienes disponible <b>Gemini 4 Hydrogen</b> con una cuota que se recarga <b>cada 7 días</b>. Lo más importante es ajustar el "
        "<b>Thinking effort</b> (nivel de esfuerzo) pasando el ratón o pulsando la flecha <code>&gt;</code> junto al nombre del modelo:",
        body_style
    ))

    mod_data = [
        [Paragraph("Nivel en Gemini 4 Hydrogen", t_head), Paragraph("Gasto de Cuota", t_head), Paragraph("Cuándo usarlo en este proyecto", t_head)],
        [Paragraph("<b>Low</b> (Recomendado diario)", t_cell_b), Paragraph("Muy bajo", t_cell), Paragraph("Cambiar colores, textos, tamaños de letra, añadir botones o corregir detalles pequeños.", t_cell)],
        [Paragraph("<b>Medium</b> (Construcción)", t_cell_b), Paragraph("Moderado", t_cell), Paragraph("Crear tu módulo HTML completo por primera vez a partir de los requisitos.", t_cell)],
        [Paragraph("<b>High / Extra High</b>", t_cell_b), Paragraph("Muy alto (¡Peligro!)", t_cell), Paragraph("<b>NO usar en cuenta gratuita.</b> Agota el cupo semanal en pocos mensajes.", t_cell)],
    ]
    story.append(styled_table(mod_data, [150, 100, 265.27], c_emerald))
    story.append(Spacer(1, 10))

    story.append(make_callout(
        "🆘 Qué hacer si te sale «Model quota reached»",
        "Si ves el aviso de cuota agotada hasta una fecha concreta (ej. dentro de 5–6 días):<br/>"
        "<b>1. Plan B inmediato:</b> Cierra sesión en Antigravity e inicia sesión con una <b>2ª cuenta Google gratuita</b> de respaldo para seguir trabajando al instante.<br/>"
        "<b>2. Prevención:</b> Comprueba siempre antes de enviar que abajo pone <b>Low</b> o <b>Medium</b> (nunca <i>High</i>).",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))

    # =========================================================================
    # SECCIÓN 2: CUÁNDO CAMBIAR DE CHAT (+ NEW CHAT)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. Cuándo Abrir un Chat Nuevo (+ New Chat)",
        "La regla de oro para que la IA no se confunda ni multiplique el consumo de tu cuota.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Cada vez que escribes en el mismo chat, Antigravity vuelve a leer <b>toda la conversación anterior desde el principio</b>. "
        "Si mantienes un chat muy largo (20 o 30 mensajes), cada pregunta nueva consume mucha más cuota y además la IA empieza a mezclarse.",
        body_style
    ))
    story.append(Spacer(1, 4))

    chat_data = [
        [Paragraph("Situación", t_head), Paragraph("¿Abrir `+ New Chat`?", t_head), Paragraph("Motivo práctico", t_head)],
        [Paragraph("<b>Empezar un módulo o ejercicio nuevo</b>", t_cell_b), Paragraph("<b>SÍ, siempre</b>", t_cell), Paragraph("Empiezas con mente limpia y consumo mínimo de cuota.", t_cell)],
        [Paragraph("<b>Pedir 2 o 3 retoques sobre el mismo HTML</b>", t_cell_b), Paragraph("No (sigue en el mismo)", t_cell), Paragraph("Son ajustes cortos dentro de la misma tarea.", t_cell)],
        [Paragraph("<b>La IA repite el mismo fallo 2 veces</b>", t_cell_b), Paragraph("<b>SÍ, abre chat nuevo</b>", t_cell), Paragraph("Cortas el bucle y le das la orden limpia desde cero.", t_cell)],
        [Paragraph("<b>Cambiar de tema o de archivo distinto</b>", t_cell_b), Paragraph("<b>SÍ, siempre</b>", t_cell), Paragraph("Evitas arrastrar contexto inútil que gasta cuota.", t_cell)],
    ]
    story.append(styled_table(chat_data, [185, 110, 220.27], c_blue))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Reglas Rápidas de Entrega y Dudas", h2_style))
    story.append(Paragraph("• <b>Solo tu carpeta:</b> Pide a Antigravity que trabaje únicamente dentro de tu carpeta en <code>modulos/</code> (nunca modificar archivos de otro compañero ni la portada principal).", bullet_style))
    story.append(Paragraph("• <b>Estilo +65 obligatorio:</b> Fondo claro, letra grande y legible, botones amplios y cero menús ocultos.", bullet_style))
    story.append(Paragraph("• <b>Dudas sin WhatsApp privado:</b> Pregunta primero a tu Antigravity pegando el error; si persiste, usa <b>GitHub Discussions</b> o los primeros 15 min de la sesión presencial.", bullet_style))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
