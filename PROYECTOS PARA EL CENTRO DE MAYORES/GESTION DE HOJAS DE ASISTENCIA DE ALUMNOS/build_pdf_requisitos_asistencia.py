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
PDF_OUT = os.path.join(BASE_DIR, "ESPECIFICACION_REQUISITOS_ASISTENCIA_MAYORES.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Especificación de Requisitos: Gestión de Hojas de Asistencia de Alumnos",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_amber = colors.HexColor('#B45309')
    c_emerald = colors.HexColor('#047857')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=18, leading=22, textColor=c_navy, spaceAfter=5, alignment=0
    )
    subtitle_style = ParagraphStyle(
        'SubMain', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.8, leading=13.8, textColor=c_muted, spaceAfter=8
    )
    sec_title_style = ParagraphStyle(
        'SecTitle', parent=styles['Heading1'], fontName='Helvetica-Bold',
        fontSize=14, leading=17.5, textColor=c_navy, spaceAfter=2
    )
    sec_sub_style = ParagraphStyle(
        'SecSub', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.8, leading=12, textColor=c_slate, spaceAfter=0
    )
    h2_style = ParagraphStyle(
        'H2Custom', parent=styles['Heading2'], fontName='Helvetica-Bold',
        fontSize=11, leading=14.5, textColor=c_blue, spaceBefore=8, spaceAfter=3.5
    )
    body_style = ParagraphStyle(
        'BodyCustom', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.6, leading=13.2, textColor=c_slate, spaceAfter=5
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=3.5
    )
    box_title_style = ParagraphStyle(
        'BoxTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=10, leading=13.5, textColor=c_navy, spaceAfter=3
    )
    t_head = ParagraphStyle(
        'TH', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.8, leading=11.8, textColor=colors.white
    )
    t_cell = ParagraphStyle(
        'TC', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.7, leading=12.2, textColor=c_slate
    )
    t_cell_b = ParagraphStyle(
        'TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.7, leading=12.2, textColor=c_navy
    )

    def make_section_banner(number_title, subtitle_text, bg_hex='#FFFBEB', border_hex='#B45309'):
        content = [
            Paragraph(number_title, sec_title_style),
            Paragraph(subtitle_text, sec_sub_style),
        ]
        tbl = Table([[content]], colWidths=[CONTENT_WIDTH])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ('LINEBEFORE', (0, 0), (0, -1), 4.5, colors.HexColor(border_hex)),
            ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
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
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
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
            ('TOPPADDING', (0, 0), (-1, -1), 5.5),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 5.5),
            ('LEFTPADDING', (0, 0), (-1, -1), 7),
            ('RIGHTPADDING', (0, 0), (-1, -1), 7),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        return tbl

    story = []

    # =========================================================================
    # PORTADA / VISIÓN GENERAL
    # =========================================================================
    story.append(Paragraph("Especificación de Requisitos: Gestión de Hojas de Asistencia", title_style))
    story.append(Paragraph(
        "<b>Aplicación de Control Mensual de Clases del Centro de Mayores con Análisis por Foto e IA</b><br/>"
        "Documento guía para diseñar y construir el sistema completo en 2 grandes funcionalidades: "
        "<b>1) Generación mensual de listas imprimibles tipo Excel</b> y <b>2) Lectura automática de fotos con IA para el resumen del mes</b>.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_amber, spaceBefore=0, spaceAfter=10))

    story.append(make_callout(
        "📋 ¿Qué problema real resuelve esta aplicación?",
        "En las clases y talleres del Centro de Mayores el profesor pasa lista en papel cada día porque es rápido y no "
        "interrumpe la clase. Sin embargo, al final de cada mes toca sumar manualmente las asistencias, faltas y faltas "
        "justificadas de cada alumno en cada grupo. Esta herramienta automatiza tanto la <b>creación de la hoja mensual</b> "
        "como el <b>recuento automático a partir de una foto</b> hecha con el móvil.",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Ciclo Completo de Uso (De Principio a Fin de Mes)", h2_style))
    ciclo_data = [
        [Paragraph("Paso", t_head), Paragraph("Momento", t_head), Paragraph("Qué hace el Profesor / Usuario", t_head), Paragraph("Qué hace la Aplicación", t_head)],
        [
            Paragraph("<b>1</b>", t_cell_b),
            Paragraph("Inicio de mes", t_cell),
            Paragraph("Elige el mes, la clase/taller y pulsa Imprimir.", t_cell),
            Paragraph("Genera la hoja cuadrícula tipo Excel con nombres y cabeceras de fecha en blanco.", t_cell)
        ],
        [
            Paragraph("<b>2</b>", t_cell_b),
            Paragraph("Cada día de clase", t_cell),
            Paragraph("Escribe la fecha arriba y anota <code>Sí</code>, <code>No</code> o <code>J</code> en los cuadritos.", t_cell),
            Paragraph("(Trabajo cómodo en papel, sin depender de ordenador ni internet en el aula).", t_cell)
        ],
        [
            Paragraph("<b>3</b>", t_cell_b),
            Paragraph("Final de mes", t_cell),
            Paragraph("Hace una foto con el móvil a cada hoja rellenada y la sube a la web.", t_cell),
            Paragraph("La IA lee las fotos, interpreta los cuadritos manuscritos y genera el resumen mensual.", t_cell)
        ],
    ]
    story.append(styled_table(ciclo_data, [40, 85, 195, 195.27], c_navy))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Requisitos Transversales de Privacidad y Usabilidad", h2_style))
    story.append(Paragraph("• <b>Privacidad (LOPD):</b> Las listas con nombres y apellidos de alumnos pertenecen exclusivamente al panel interno del profesor/secretaría (nunca se publican en la web abierta).", bullet_style))
    story.append(Paragraph("• <b>Interfaz Clara y Directa:</b> Botones grandes, tipografía legible y flujo guiado en pocos clics.", bullet_style))

    # =========================================================================
    # SECCIÓN 1: FUNCIONALIDAD 1 - LISTA MENSUAL IMPRIMIBLE TIPO EXCEL
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. Funcionalidad 1: Lista Mensual Imprimible (Formato Tipo Excel)",
        "Generación automática de la hoja de asistencia de cada clase lista para imprimir en papel y rellenar a mano.",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Requisitos Funcionales de la Hoja Imprimible", h2_style))
    story.append(Paragraph("• <b>Gestión de Clases y Alumnos:</b> Poder seleccionar la clase o taller (ej. <i>Robótica e IA</i>, <i>Gimnasia Suave</i>, <i>Baile de Salón</i>) y mantener su listado oficial de alumnos (alta, baja o importación desde CSV/Excel).", bullet_style))
    story.append(Paragraph("• <b>Selector de Mes y Número de Columnas:</b> Elegir el mes/año y el número de sesiones previstas (ej. 4, 8 o 10 columnas de fechas).", bullet_style))
    story.append(Paragraph("• <b>Estructura Exacta de la Cuadrícula (Formato Actual):</b>", bullet_style))
    story.append(Paragraph("   – <b>Primera columna:</b> <i>Nombres y Apellidos del Alumno</i> (ordenado alfabéticamente, ancho suficiente para lectura cómoda).", bullet_style))
    story.append(Paragraph("   – <b>Siguientes columnas (Fechas de clase):</b> El encabezado superior de cada columna debe salir <b>en blanco</b> para que el profesor escriba la fecha a mano el día que imparte la clase.", bullet_style))
    story.append(Paragraph("   – <b>Cuadritos interiores:</b> Celdas amplias y bien delimitadas con bordes nítidos para anotar a mano <b><code>Sí</code></b> (asiste), <b><code>No</code></b> (falta) o <b><code>J</code></b> (falta justificada).", bullet_style))
    story.append(Paragraph("• <b>Impresión Limpia (A4):</b> Botón <b><code>🖨️ Imprimir Hoja del Mes</code></b> con estilos de impresión (<code>@media print</code>) que oculten menús y botones, dejando solo el título de la clase/mes, la tabla y una pequeña leyenda (<i>Sí = Asiste | No = Falta | J = Justificada</i>).", bullet_style))

    story.append(Spacer(1, 6))
    story.append(Paragraph("Ejemplo Visual Exacto del Formato de Hoja Imprimible", h2_style))
    mock_excel = [
        [Paragraph("<b>Nombre y Apellidos del Alumno</b>", t_cell_b), Paragraph("Fecha:<br/>____/____", t_cell), Paragraph("Fecha:<br/>____/____", t_cell), Paragraph("Fecha:<br/>____/____", t_cell), Paragraph("Fecha:<br/>____/____", t_cell)],
        [Paragraph("García López, María", t_cell), Paragraph("Sí", t_cell), Paragraph("Sí", t_cell), Paragraph("J", t_cell), Paragraph("Sí", t_cell)],
        [Paragraph("Martínez Ruiz, Antonio", t_cell), Paragraph("Sí", t_cell), Paragraph("No", t_cell), Paragraph("Sí", t_cell), Paragraph("Sí", t_cell)],
        [Paragraph("Sánchez Pérez, Carmen", t_cell), Paragraph("J", t_cell), Paragraph("Sí", t_cell), Paragraph("Sí", t_cell), Paragraph("No", t_cell)],
    ]
    story.append(styled_table(mock_excel, [195.27, 80, 80, 80, 80], colors.HexColor('#D97706')))

    # =========================================================================
    # SECCIÓN 2: FUNCIONALIDAD 2 - FOTO CON IA Y RESUMEN MENSUAL
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. Funcionalidad 2: Análisis por Foto con IA y Resumen del Mes",
        "Digitalización automática de las hojas rellenadas a mano mediante fotografía y cálculo de estadísticas mensuales.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Requisitos Funcionales del Análisis con IA", h2_style))
    story.append(Paragraph("• <b>Subida de Fotos (Individual o por Lote):</b> Zona clara de arrastrar/seleccionar imagen (JPG/PNG desde móvil o tablet) para subir la foto de una hoja o las fotos de todas las clases del mes.", bullet_style))
    story.append(Paragraph("• <b>Reconocimiento Inteligente (Visión Artificial / Gemini):</b> Al analizar cada hoja fotografiada, la IA debe extraer de forma estructurada:", bullet_style))
    story.append(Paragraph("   1. Nombre de la clase y mes indicados en la cabecera.", bullet_style))
    story.append(Paragraph("   2. Fechas escritas a mano en los encabezados en blanco de cada columna.", bullet_style))
    story.append(Paragraph("   3. Cada fila de alumno con sus marcas manuscritas interpretadas como <code>Sí</code>, <code>No</code> o <code>J</code> (y señalar con aviso si algún cuadrito es ilegible para que el profesor lo confirme).", bullet_style))
    story.append(Paragraph("• <b>Resumen Mensual Automático:</b> Con los datos extraídos de todas las hojas, la aplicación genera el cuadro resumen del mes:", bullet_style))

    res_data = [
        [Paragraph("Indicador en el Resumen Mensual", t_head), Paragraph("Descripción del Cálculo Automático", t_head)],
        [
            Paragraph("<b>Totales por Alumno</b>", t_cell_b),
            Paragraph("Número total de <b>Sí</b> (asistencias), <b>No</b> (faltas sin justificar) y <b>J</b> (faltas justificadas) de cada alumno en el mes.", t_cell)
        ],
        [
            Paragraph("<b>Porcentaje de Asistencia (%)</b>", t_cell_b),
            Paragraph("Cálculo del % de asistencia individual por alumno y media global de la clase.", t_cell)
        ],
        [
            Paragraph("<b>Alertas de Absentismo</b>", t_cell_b),
            Paragraph("Aviso visual destacado cuando un alumno acumula 3 o más faltas seguidas para seguimiento del centro.", t_cell)
        ],
        [
            Paragraph("<b>Exportación del Resumen</b>", t_cell_b),
            Paragraph("Botón para descargar el resumen mensual en formato <b>CSV/Excel</b> o imprimir el informe del mes.", t_cell)
        ],
    ]
    story.append(Spacer(1, 4))
    story.append(styled_table(res_data, [155, 360.27], c_blue))

    # =========================================================================
    # SECCIÓN 3: DINÁMICA EN 3 FASES Y VALIDACIÓN EN CLASE
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "3. Dinámica en 3 Fases y Pruebas de Validación",
        "Cómo se trabaja este proyecto entre toda la clase y el grupo avanzado, y cómo se comprueba que funciona al 100 %.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "🔄 Organización en 3 Fases (Igual que la Web del Centro)",
        "<b>• Fase 1 — Definición de Requisitos (Toda la clase):</b> Se analiza entre todos cómo se pasa lista hoy en papel y se validan los requisitos de este documento.<br/>"
        "<b>• Fase 2 — Construcción Técnica (Grupo Avanzado con Antigravity en su PC):</b> Los alumnos voluntarios construyen el generador de listas imprimibles tipo Excel y el módulo de análisis por foto con IA.<br/>"
        "<b>• Fase 3 — Carga y Prueba Real en Clase (Toda la clase en grupos):</b> Con el líder que desarrolló el módulo, los alumnos crean una lista de prueba, la imprimen, la rellenan a mano con <code>Sí</code>, <code>No</code> y <code>J</code>, le hacen una foto y verifican el resumen mensual.",
        bg_hex='#ECFDF5', border_hex='#059669'
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Checklist de Aprobado (Criterios de Entrega)", h2_style))
    story.append(Paragraph("1. <b>Hoja Imprimible Exacta:</b> Al imprimir en A4 salen los nombres en la columna 1, las cabeceras de fecha completamente en blanco y los cuadritos amplios y claros.", bullet_style))
    story.append(Paragraph("2. <b>Lectura Fiable de Foto:</b> Al subir la foto de una hoja rellenada a mano, la IA devuelve la tabla digitalizada permitiendo corregir manualmente cualquier duda antes de guardar.", bullet_style))
    story.append(Paragraph("3. <b>Resumen Mensual Completo:</b> Muestra correctamente la suma de <code>Sí</code>, <code>No</code>, <code>J</code> y el % de asistencia por alumno y por clase, con opción de descarga.", bullet_style))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
