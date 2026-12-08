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
    c_purple = colors.HexColor('#6D28D9')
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
        fontSize=9.4, leading=13.2, textColor=c_slate, spaceAfter=4.5
    )
    prompt_style = ParagraphStyle(
        'PromptCustom', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.1, leading=13.2, textColor=c_navy, spaceAfter=2
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=4
    )
    box_title_style = ParagraphStyle(
        'BoxTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=9.8, leading=13, textColor=c_navy, spaceAfter=3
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

    def make_callout(title_text, body_html, bg_hex='#F8FAFC', border_hex='#2563EB', is_prompt=False):
        content = [
            Paragraph(title_text, box_title_style),
            Paragraph(body_html, prompt_style if is_prompt else body_style),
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
            ('LEFTPADDING', (0, 0), (-1, -1), 6.5),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6.5),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        return tbl

    story = []

    # =========================================================================
    # PORTADA / VISIÓN GENERAL DEL FLUJO DE TRABAJO
    # =========================================================================
    story.append(Paragraph("Guía de Trabajo de la Web de Mayores con Antigravity", title_style))
    story.append(Paragraph(
        "<b>Documento Único para Constructores: Pasos en Casa, Prompts, Modelos, Chats y Dudas</b><br/>"
        "Descarga de Classroom esta Guía y el formulario relleno en clase, guárdalos en tu carpeta local y trabaja paso a paso "
        "sin comandos técnicos ni tener que volver a abrir Classroom.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_blue, spaceBefore=0, spaceAfter=8))

    story.append(make_callout(
        "🧩 Idea Principal: Todo en un Único Documento Local",
        "En Classroom (Tema <b>Proyectos ➔ Mapa único ➔ Web del Centro de Mayores</b>) encontrarás en primer lugar esta Guía "
        "y el formulario de requisitos rellenado en clase. Los descargas a tu carpeta <b>Web del Centro de Mayores</b> "
        "y a partir de ahí trabajas <b>100% en tu ordenador</b>: aquí dentro tienes tanto los <b>Prompts listos para copiar</b> "
        "como el <b>enlace privado de GitHub</b>.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Resumen General del Proyecto (Clase y Casa)", h2_style))
    flujo_data = [
        [Paragraph("Fase", t_head), Paragraph("Dónde / Quién", t_head), Paragraph("Qué ocurre exactamente", t_head)],
        [Paragraph("<b>1. Requisitos</b>", t_cell_b), Paragraph("Clase (Todos)", t_cell), Paragraph("Decidimos por grupos qué debe tener cada módulo usando los formularios guiados.", t_cell)],
        [Paragraph("<b>2. Encargo</b>", t_cell_b), Paragraph("Clase (Profesor)", t_cell), Paragraph("El profesor rellena lo acordado, enseña la maqueta y publica esta Guía + el formulario en el Mapa de <b>Proyectos</b>.", t_cell)],
        [Paragraph("<b>3. Construcción</b>", t_cell_b), Paragraph("Casa (Tú en local)", t_cell), Paragraph("Sigues los 8 pasos del Apartado 1, copias los Prompts del Apartado 2 y avisas por el chat privado de GitHub.", t_cell)],
        [Paragraph("<b>4. Integración</b>", t_cell_b), Paragraph("Profesor", t_cell), Paragraph("El profesor recoge los HTML de cada constructor y los suma dentro de la web oficial del Centro.", t_cell)],
        [Paragraph("<b>5. Pruebas Reales</b>", t_cell_b), Paragraph("Clase (Todos)", t_cell), Paragraph("Volvemos a clase a cargar datos reales y comprobar que todo funciona en móvil, tablet y ordenador.", t_cell)],
    ]
    story.append(styled_table(flujo_data, [92, 115, 308.27], c_navy))

    # =========================================================================
    # SECCIÓN 1: PASOS EXACTOS DEL ALUMNO AL LLEGAR A CASA
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. Tus Pasos Exactos al Llegar a Casa",
        "Desde que abres Antigravity hasta que subes tu HTML y avisas al profesor.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Sigue este orden exacto. No necesitas escribir comandos técnicos ni manejar GitHub a mano: todo se lo pides a Antigravity:",
        body_style
    ))
    story.append(Spacer(1, 4))

    story.append(Paragraph(
        "<b>Antes de empezar (solo la 1ª vez):</b> Revisa tu correo electrónico y pulsa el botón <b>«Accept invitation»</b> en la invitación de GitHub "
        "que te habrá enviado el profesor (caduca a los 7 días). Sin aceptar esa invitación no podrás entrar al chat privado ni subir tu HTML.",
        body_style
    ))
    story.append(Spacer(1, 4))

    pasos_casa = [
        [Paragraph("Paso", t_head), Paragraph("Qué haces exactamente en tu ordenador", t_head)],
        [Paragraph("<b>Paso 1</b><br/>Abrir carpeta base", t_cell_b),
         Paragraph("Abre <b>Antigravity</b> en tu PC y sitúate en tu carpeta <b>MIS PROYECTOS</b>.", t_cell)],
        [Paragraph("<b>Paso 2</b><br/>Crear tu carpeta", t_cell_b),
         Paragraph("Pide a <b>Antigravity</b>: <i>«Crea dentro de MIS PROYECTOS una carpeta llamada Web del Centro de Mayores»</i>.", t_cell)],
        [Paragraph("<b>Paso 3</b><br/>Descargar de Classroom", t_cell_b),
         Paragraph("Entra en <b>Classroom ➔ Tema Proyectos ➔ Mapa único ➔ Web del Centro de Mayores</b>. Descarga <b>esta Guía (PDF)</b> (en primer lugar) y el <b>formulario relleno en clase</b>.", t_cell)],
        [Paragraph("<b>Paso 4</b><br/>Guardar todo en local", t_cell_b),
         Paragraph("Mueve <b>esta Guía</b> y el <b>formulario</b> desde <i>Descargas</i> hasta tu carpeta <b>Web del Centro de Mayores</b>. Ya puedes cerrar Classroom y abrir esta Guía desde tu propia carpeta.", t_cell)],
        [Paragraph("<b>Paso 5</b><br/>Formulario + Prompt", t_cell_b),
         Paragraph("En un chat nuevo de Antigravity: <b>1º</b> adjunta o copia el formulario relleno y <b>2º</b> copia y pega el <b>Prompt Generador</b> que tienes en el <b>Apartado 2.1</b> de esta misma Guía.", t_cell)],
        [Paragraph("<b>Paso 6</b><br/>Revisar tu HTML", t_cell_b),
         Paragraph("Antigravity guardará tu <b>archivo HTML</b> dentro de <b>Web del Centro de Mayores</b>. Ábrelo con doble clic en tu navegador para comprobar que se ve y funciona bien (si no lo encuentras, pide a Antigravity: <i>«Ábreme mi archivo HTML en el navegador»</i>).", t_cell)],
        [Paragraph("<b>Paso 7</b><br/>Subir a GitHub", t_cell_b),
         Paragraph("Copia y pega en Antigravity el <b>Prompt de Subida a GitHub</b> que tienes en el <b>Apartado 2.2</b> de esta misma Guía (Antigravity hace toda la subida por ti; la primera vez puede abrirse una ventana pidiendo iniciar sesión en tu cuenta gratuita de GitHub, acéptala normalmente).", t_cell)],
        [Paragraph("<b>Paso 8</b><br/>Avisar en GitHub", t_cell_b),
         Paragraph("Pulsa el enlace de <b>GitHub Discussions</b> del <b>Apartado 5</b> de esta misma Guía y escribe un mensaje breve avisando de que tu trabajo ya está hecho y subido.", t_cell)],
    ]
    story.append(styled_table(pasos_casa, [110, 405.27], c_blue))

    # =========================================================================
    # SECCIÓN 2: PROMPTS LISTOS PARA COPIAR Y PEGAR (PASO 5 Y PASO 7)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. Prompts Listos para Copiar y Pegar en Antigravity",
        "Copia exactamente estos dos textos cuando llegues al Paso 5 y al Paso 7.",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("2.1 Prompt Generador del HTML (Para usar en el Paso 5)", h2_style))
    story.append(Paragraph(
        "Primero adjunta o pega en el chat de Antigravity el <b>formulario relleno en clase</b>, y justo después copia y pega este Prompt:",
        body_style
    ))
    story.append(make_callout(
        "📋 COPIAR ESTE PROMPT (PASO 5 — CREAR TU MÓDULO HTML)",
        "A partir del formulario de requisitos que te adjunto, créame un <b>único archivo HTML autónomo</b> (con su CSS y JavaScript "
        "dentro del mismo archivo) y guárdalo en mi carpeta actual <b>Web del Centro de Mayores</b> con el nombre <b>[nombre_modulo].html</b>.<br/><br/>"
        "<b>Diseño obligatorio adaptado a personas mayores (+65):</b><br/>"
        "• Fondo claro y limpio de alto contraste (blanco o gris muy suave con texto oscuro).<br/>"
        "• Letra grande y muy legible (mínimo 18 px en textos y 20 px en botones).<br/>"
        "• Botones amplios, claros y fáciles de pulsar tanto en ordenador como en móvil o tablet.<br/>"
        "• Cero menús ocultos, cero tecnicismos y navegación intuitiva paso a paso.<br/>"
        "• Incluye datos de ejemplo realistas para poder probarlo al instante en el navegador.",
        bg_hex='#FFFBEB', border_hex='#B45309', is_prompt=True
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("2.2 Prompt de Subida a GitHub (Para usar en el Paso 7)", h2_style))
    story.append(Paragraph(
        "El profesor asignará en clase un número fijo de carpeta a cada constructor (<code>constructor_1</code>, <code>constructor_2</code>, "
        "<code>constructor_3</code>...). Cuando ya hayas comprobado en el navegador que tu HTML funciona bien, sustituye "
        "<code>[nombre_modulo]</code> y <code>[tu_numero]</code> por los tuyos y copia este Prompt en Antigravity:",
        body_style
    ))
    story.append(make_callout(
        "🚀 COPIAR ESTE PROMPT (PASO 7 — SUBIR TU HTML A GITHUB)",
        "Sube únicamente mi archivo HTML generado (<b>[nombre_modulo].html</b>) que está en mi carpeta <b>Web del Centro de Mayores</b> "
        "al repositorio privado de entregas en GitHub: <b>[URL DEL REPOSITORIO PRIVADO]</b>, guardándolo dentro de la carpeta "
        "<b>entregas/constructor_[tu_numero]/</b> (por ejemplo, <i>constructor_1</i>, <i>constructor_2</i>, según el número asignado en clase).<br/><br/>"
        "Haz toda la conexión y subida por mí sin tocar ni borrar ningún archivo de otros compañeros.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8', is_prompt=True
    ))

    # =========================================================================
    # SECCIÓN 3: ELECCIÓN DE MODELO Y CUOTA GRATUITA EN ANTIGRAVITY
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "3. Elección de Modelo y Cuota Gratuita en Antigravity",
        "Qué nivel elegir abajo en el chat para que tu cuota semanal rinda al máximo sin pagar plan Pro.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "En la cuenta gratuita de Antigravity, los demás modelos (<i>Neon, Carbon, Claude, Orchestrator</i>) aparecen bloqueados o son de pago, "
        "y tienes disponible <b>Gemini 4 Hydrogen</b> con una cuota que se recarga <b>cada 7 días</b>. Lo más importante es ajustar el "
        "<b>Thinking effort</b> (nivel de esfuerzo) pasando el ratón o pulsando la flecha <code>&gt;</code> junto al nombre del modelo:",
        body_style
    ))
    story.append(Spacer(1, 4))

    mod_data = [
        [Paragraph("Nivel en Gemini 4 Hydrogen", t_head), Paragraph("Gasto de Cuota", t_head), Paragraph("Cuándo usarlo en este proyecto", t_head)],
        [Paragraph("<b>Low</b> (Recomendado diario)", t_cell_b), Paragraph("Muy bajo", t_cell), Paragraph("Cambiar colores, textos, tamaños de letra, añadir botones o corregir detalles pequeños.", t_cell)],
        [Paragraph("<b>Medium</b> (Construcción)", t_cell_b), Paragraph("Moderado", t_cell), Paragraph("Crear tu módulo HTML completo por primera vez en el Paso 5.", t_cell)],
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
    # SECCIÓN 4: CUÁNDO ABRIR UN CHAT NUEVO (+ NEW CHAT)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "4. Cuándo Abrir un Chat Nuevo (+ New Chat)",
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

    # =========================================================================
    # SECCIÓN 5: CHAT PRIVADO DEL PROYECTO Y DUDAS (GITHUB DISCUSSIONS)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "5. Chat Privado de Entrega y Dudas (GitHub Discussions)",
        "Cómo acceder directamente desde esta guía local para avisar de tu entrega o preguntar dudas.",
        bg_hex='#F5F3FF', border_hex='#6D28D9'
    ))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "🔗 Enlace Directo al Chat Privado del Proyecto (Sin Volver a Classroom)",
        "El repositorio de trabajo es <b>privado</b>: solo pueden entrar el profesor y los alumnos constructores invitados con su cuenta gratuita de GitHub.<br/><br/>"
        "👉 <b>Acceso directo a GitHub Discussions:</b> "
        "<font color='#1D4ED8'><u><link href='https://github.com'>[AQUÍ IRÁ EL ENLACE DIRECTO AL REPOSITORIO PRIVADO / DISCUSSIONS]</link></u></font><br/>"
        "<i>(Inicia sesión con tu cuenta gratuita de GitHub la primera vez que pulses el enlace).</i>",
        bg_hex='#F5F3FF', border_hex='#6D28D9'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("A. Cómo Avisar de que Tu Entrega Está Subida", h2_style))
    story.append(Paragraph(
        "• <b>1. Entra en GitHub Discussions:</b> Pulsa el enlace de arriba, inicia sesión con tu cuenta gratuita de GitHub "
        "y haz clic arriba en la pestaña <b>Discussions</b> (icono 💬).",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>2. Abre un aviso nuevo:</b> Pulsa el botón verde <b>New discussion</b> y escribe en el título tu módulo, tu número de Constructor y "
        "<b>tu Nombre y Apellidos</b> (ej. <i>«Módulo Excursiones terminado — Constructor 1 (José García Pérez)»</i>).",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>3. Firma siempre con tu Nombre y Apellidos + Nº de Constructor:</b> En el correo que recibe el profesor aparece tu usuario personal de GitHub "
        "(que puede ser un apodo) y no tu número de Constructor. Por eso, firma siempre al final del mensaje con tu <b>Nombre, Apellidos y Constructor Nº</b> y pulsa <b>Start discussion</b>.",
        bullet_style
    ))
    story.append(Spacer(1, 6))

    story.append(Paragraph("B. Cómo Preguntar si Tienes una Duda o Error Técnico", h2_style))
    story.append(Paragraph(
        "• <b>1º Pregunta primero a tu Antigravity:</b> Si algo no se ve bien o sale un error, copia el fallo o pega una captura "
        "de pantalla en el chat de Antigravity y pídele que lo corrija.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>2º Si el fallo sigue, escríbenos en GitHub Discussions:</b> Abre un mensaje nuevo en <b>Discussions</b> contando qué ocurre "
        "(puedes pegar capturas) y <b>firmando con tu Nombre y Apellidos</b>. Al profesor le llegará un correo automático al instante y te responderá ahí mismo.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>3º En clase:</b> Si prefieres verlo en persona, lo resolvemos en los primeros 15 minutos de la siguiente sesión.",
        bullet_style
    ))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
