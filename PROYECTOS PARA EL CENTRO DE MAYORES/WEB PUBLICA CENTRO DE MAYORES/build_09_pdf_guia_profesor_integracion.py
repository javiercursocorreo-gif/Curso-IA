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
PDF_OUT = os.path.join(BASE_DIR, "09_GUIA_PROFESOR_INTEGRACION_WEB_MAYORES.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Guía del Profesor: Gestión, Recepción e Integración de la Web de Mayores",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_amber = colors.HexColor('#B45309')
    c_purple = colors.HexColor('#6D28D9')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=17.2, leading=21.2, textColor=c_navy, spaceAfter=5, alignment=0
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
        fontSize=9.4, leading=13.2, textColor=c_slate, spaceAfter=4.5
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=4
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
        fontSize=8.6, leading=12, textColor=c_slate
    )
    t_cell_b = ParagraphStyle(
        'TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.6, leading=12, textColor=c_navy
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
            ('TOPPADDING', (0, 0), (-1, -1), 5.5),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 5.5),
            ('LEFTPADDING', (0, 0), (-1, -1), 6.5),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6.5),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        return tbl

    story = []

    # =========================================================================
    # PORTADA: GUÍA EXCLUSIVA DEL PROFESOR
    # =========================================================================
    story.append(Paragraph("Guía del Profesor: Recepción e Integración de la Web de Mayores", title_style))
    story.append(Paragraph(
        "<b>Documento Interno del Docente (No entregar a los alumnos)</b><br/>"
        "Qué preparar una sola vez, cómo recibir los avisos de entrega en GitHub Discussions y qué decirle exactamente "
        "a tu asistente Antigravity para unir los HTML de los constructores y publicar la web final.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_blue, spaceBefore=0, spaceAfter=8))

    story.append(make_callout(
        "🎯 Resumen de tu Rol como Integrador",
        "Los alumnos construyen cada módulo HTML por separado en su casa y avisan en <b>GitHub Discussions</b>. "
        "Tú no tienes que picar código ni unir archivos a mano: cuando todos hayan terminado, simplemente le das la orden "
        "a tu <b>Antigravity</b> para que descargue sus entregas, las revise, las armonice visualmente y genere la web final lista para publicar.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Visión Rápida de tus 3 Momentos de Trabajo", h2_style))
    fases_prof = [
        [Paragraph("Momento", t_head), Paragraph("Qué haces tú", t_head)],
        [Paragraph("<b>1. Preparación (1 sola vez)</b>", t_cell_b),
         Paragraph("Creas el repositorio privado en GitHub, activas <b>Discussions</b> y <b>Watch</b>, invitas a los constructores y publicas el Mapa de <b>Proyectos</b> en Classroom.", t_cell)],
        [Paragraph("<b>2. Seguimiento desde casa</b>", t_cell_b),
         Paragraph("Recibes en tu Gmail los avisos de dudas o de <i>«Trabajo terminado»</i> desde GitHub Discussions y contestas cuando haga falta.", t_cell)],
        [Paragraph("<b>3. Integración y publicación</b>", t_cell_b),
         Paragraph("Cuando todos han subido su HTML, pides a tu Antigravity que integre los módulos y cree/actualice la Web Oficial para probarla en clase.", t_cell)],
    ]
    story.append(styled_table(fases_prof, [145, 370.27], c_navy))

    # =========================================================================
    # SECCIÓN 1: PREPARACIÓN INICIAL (GITHUB PRIVADO + CLASSROOM)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. Preparación Inicial (Solo la Primera Vez)",
        "Cómo dejar listo el repositorio privado con avisos al correo y el Mapa en Classroom.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("A. Configurar el Repositorio Privado en GitHub", h2_style))
    story.append(Paragraph(
        "• <b>1. Crear repositorio privado:</b> En tu cuenta de GitHub, crea un repositorio nuevo en modo <b>Private</b> "
        "(por ejemplo, <code>web-mayores-entregas</code>). Puedes pedirle a Antigravity que lo cree o hacerlo en 1 minuto en la web de GitHub.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>2. Activar el chat privado (Discussions):</b> Entra en <b>Settings ➔ Features</b> y marca la casilla <b>Discussions</b>. "
        "Así aparecerá la pestaña 💬 Discussions arriba del todo.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>3. Activar tus notificaciones por correo:</b> Arriba a la derecha del repositorio, pulsa en el botón <b>Watch</b> (ojo) "
        "y marca <b>All Activity</b>. Desde ese momento, cada mensaje de un alumno en Discussions te llegará al instante a tu Gmail.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>4. Invitar a los constructores:</b> Entra en <b>Settings ➔ Collaborators ➔ Add people</b> y añade el usuario o correo de GitHub "
        "de cada alumno constructor (con permiso <i>Write</i> para que su Antigravity pueda subir su HTML). <b>Muy importante:</b> recuerda en clase "
        "que abran su correo y pulsen <b>«Accept invitation»</b> (las invitaciones caducan a los 7 días). Si un constructor lo deja y entra otro, "
        "quitas al antiguo de <i>Collaborators</i>, invitas al nuevo y le asignas el mismo número fijo (<code>constructor_X</code>).",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>5. Actualizar el enlace en la Guía 08:</b> En cuanto crees el repositorio privado, pásame su URL para que yo sustituya "
        "<code>[URL DEL REPOSITORIO PRIVADO]</code> en los Apartados 2.2 y 5 de la <i>Guía de Trabajo (08)</i>.",
        bullet_style
    ))
    story.append(Spacer(1, 6))

    story.append(Paragraph("B. Publicar en Classroom (Tema «Proyectos» + Mapa Único)", h2_style))
    story.append(Paragraph(
        "• Crea un tema nuevo llamado <b>Proyectos</b> en Classroom y publica 1 sola vez el enlace al <b>Mapa Único de Proyectos</b> "
        "(<code>MAPA_PROYECTOS_IA.html</code>).",
        bullet_style
    ))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "📌 Checklist Pendiente del Profesor (En Orden Exacto — De Principio a Fin)",
        "<b>[ ] 1.</b> Crear el repositorio <b>Privado</b> en GitHub para entregas (ej. <code>web-mayores-entregas</code>).<br/>"
        "<b>[ ] 2.</b> Activar <b>Discussions</b> en el repositorio (<i>Settings ➔ Features ➔ marcar Discussions</i>).<br/>"
        "<b>[ ] 3.</b> Activar tus avisos por correo (arriba a la derecha: <b>Watch ➔ All Activity</b>).<br/>"
        "<b>[ ] 4.</b> Invitar a los alumnos constructores en <b>Settings ➔ Collaborators</b> (permiso <i>Write</i>) y asignarles su número fijo (<code>constructor_1</code>, <code>constructor_2</code>...).<br/>"
        "<b>[ ] 5.</b> Comprobar en clase que cada constructor pulsa <b>«Accept invitation»</b> en su correo (caduca a los 7 días).<br/>"
        "<b>[ ] 6.</b> Pasar la URL real del repositorio privado a Antigravity para rellenar <code>[URL DEL REPOSITORIO PRIVADO]</code> en la <i>Guía 08</i>.<br/>"
        "<b>[ ] 7.</b> Crear el tema <b>Proyectos</b> en Google Classroom y publicar el enlace del <b>Mapa Único de Proyectos</b> (<code>MAPA_PROYECTOS_IA.html</code>).",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))
    story.append(Paragraph(
        "• <b>2. Cómo subir los formularios rellenos al Mapa tras cada clase:</b> Al terminar de rellenar en clase el cuestionario "
        "(<code>02_CUESTIONARIO_REQUISITOS_FRONTEND.html</code> o <code>BACKEND</code>), despliega el bloque <b>«📤 Exportar Formulario Relleno»</b> "
        "en tu pantalla del profesor y pulsa <b>«📥 Descargar Formulario Relleno (.txt)»</b>. Después, abre tu chat conmigo y dime exactamente:<br/>"
        "<i>«Sube este formulario descargado al Mapa de Proyectos para el módulo [Nombre del módulo]»</i>.<br/>"
        "Yo lo subiré a GitHub Pages y actualizaré la tarjeta en <code>MAPA_PROYECTOS_IA.html</code> con la Guía 08 y el formulario listo para descargar.",
        bullet_style
    ))

    # =========================================================================
    # SECCIÓN 2: TU PARTE FINAL — CÓMO PEDIRME QUE INTEGRE Y CREE LA WEB
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. Cómo Pedirme que Integre los Módulos y Cree la Web",
        "Qué hacer exactamente cuando todos los alumnos hayan avisado de que su trabajo está subido.",
        bg_hex='#F5F3FF', border_hex='#6D28D9'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Cuando compruebes en tu correo (o en la pestaña <b>Discussions</b> de GitHub) que todos los constructores han subido su módulo HTML, "
        "solo tienes que abrir un chat nuevo con tu <b>Antigravity</b> en tu carpeta de trabajo y seguir estos pasos:",
        body_style
    ))
    story.append(Spacer(1, 4))

    story.append(make_callout(
        "📋 Frase Exacta que Me Tienes que Decir en el Chat",
        "<i>«Todos los constructores han subido ya sus módulos HTML al repositorio privado de entregas "
        "[pegar URL del repositorio privado si no lo tenemos abierto]. Descárgalos, revisa que todos funcionen bien con estilo +65, "
        "intégralos bajo una portada y menú común en la Web del Centro de Mayores y dame el comando para publicarla en GitHub Pages.»</i>",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Qué Haré Yo Automáticamente Tras Tu Orden", h2_style))
    pasos_int = [
        [Paragraph("Paso interno", t_head), Paragraph("Qué ejecuta tu asistente Antigravity", t_head)],
        [Paragraph("<b>1. Descarga de entregas</b>", t_cell_b),
         Paragraph("Sincronizo el repositorio privado para traer todos los archivos HTML que han subido los alumnos desde sus casas.", t_cell)],
        [Paragraph("<b>2. Auditoría y limpieza</b>", t_cell_b),
         Paragraph("Reviso cada HTML por separado: corrijo enlaces rotos, textos pequeños, contrastes o fallos de JavaScript para que cumplan el estándar +65.", t_cell)],
        [Paragraph("<b>3. Unificación visual</b>", t_cell_b),
         Paragraph("Creo la portada principal de la <b>Web del Centro de Mayores</b> con un menú claro (o integro los módulos como pestañas/secciones conectadas) manteniendo la misma estética en toda la web.", t_cell)],
        [Paragraph("<b>4. Entrega y despliegue</b>", t_cell_b),
         Paragraph("Te devuelvo un único <code>[COMANDO XX]</code> para subir la web integrada al repositorio público y activarla al instante en <b>GitHub Pages</b>.", t_cell)],
        [Paragraph("<b>5. Siguiente clase</b>", t_cell_b),
         Paragraph("En clase abrimos la web ya publicada desde móviles, tablets y ordenadores para cargar datos reales y hacer las pruebas finales.", t_cell)],
    ]
    story.append(styled_table(pasos_int, [130, 385.27], c_purple))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
