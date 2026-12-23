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
PDF_OUT = os.path.join(BASE_DIR, "03_ESPECIFICACION_REQUISITOS_WEB_CENTRO_MAYORES.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Especificación de Requisitos: Web Pública del Centro de Mayores",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_purple = colors.HexColor('#6D28D9')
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
    story.append(Paragraph("Especificación de Requisitos: Web del Centro de Mayores", title_style))
    story.append(Paragraph(
        "<b>Guía Funcional y Técnica para Alumnos del Grupo de Trabajo</b><br/>"
        "Documento base partiendo de <code>WEB_PUBLICA_CENTRO_MAYORES.html</code> para diseñar, construir y "
        "probar el proyecto dividido en <b>Frontend</b> (4 funciones principales + Rincón de Ayuda con vídeos y "
        "locuciones de NotebookLM) y <b>Backend</b> (Gestor de Contenidos, Pantalla TV y Estadísticas).",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_blue, spaceBefore=0, spaceAfter=10))

    story.append(make_callout(
        "🧭 ¿Qué vamos a construir?",
        "Partiendo del prototipo visual ya desarrollado (<code>WEB_PUBLICA_CENTRO_MAYORES.html</code>, "
        "<code>GESTOR_CONTENIDOS_BACKEND.html</code> y <code>PANTALLA_TV_VESTIBULO.html</code>), esta especificación "
        "detalla <b>qué debe hacer exactamente cada módulo</b> para que los alumnos que desarrollen con Antigravity en su PC "
        "sepan qué construir y luego toda la clase pueda cargar datos reales en el Backend y verlos publicados en el Frontend.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Arquitectura General del Proyecto", h2_style))
    arch_data = [
        [Paragraph("Bloque", t_head), Paragraph("Archivo Base / Referencia", t_head), Paragraph("¿Para quién es y qué resuelve?", t_head)],
        [
            Paragraph("<b>FRONTEND</b><br/>Web Pública (+65)", t_cell_b),
            Paragraph("<code>WEB_PUBLICA_CENTRO_MAYORES.html</code>", t_cell),
            Paragraph("Para los <b>socios mayores</b> desde móvil, tablet o PC. Interfaz luminosa, botones gigantes, lectura por voz, 4 funciones principales + Rincón de Ayuda con vídeos y locuciones de NotebookLM.", t_cell)
        ],
        [
            Paragraph("<b>CANAL TV</b><br/>Vestíbulo", t_cell_b),
            Paragraph("<code>PANTALLA_TV_VESTIBULO.html</code>", t_cell),
            Paragraph("Para la <b>televisión de la entrada del centro</b>. Emisión continua (1920x1080) con rotación automática cada 12 segundos y reloj digital permanente.", t_cell)
        ],
        [
            Paragraph("<b>BACKEND</b><br/>Panel de Gestión", t_cell_b),
            Paragraph("<code>GESTOR_CONTENIDOS_BACKEND.html</code>", t_cell),
            Paragraph("Para <b>alumnos redactores, profesores y secretaría</b>. Permite redactar noticias con ayuda de Gemini, aprobar borradores, editar la TV y ver estadísticas de uso.", t_cell)
        ],
    ]
    story.append(styled_table(arch_data, [105, 165, 245.27], c_navy))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Reglas Obligatorias Transversales", h2_style))
    story.append(Paragraph("• <b>Ergonomía Sénior (+65):</b> Fondo claro de alto contraste (<code>#f1f5f9</code> / <code>#ffffff</code>), texto oscuro legible, cero menús hamburguesa ocultos y tarjetas táctiles grandes.", bullet_style))
    story.append(Paragraph("• <b>Conexión de Datos en Vivo:</b> El Backend guarda los avisos en memoria compartida (<code>localStorage['centro_mayores_noticias_v1']</code> en modo aula o JSON/API en servidor) y el Frontend los muestra al instante.", bullet_style))
    story.append(Paragraph("• <b>Protección Legal y Privacidad (LOPD / Imagen / Alérgenos):</b> Prohibido publicar fotos de socios sin autorización escrita o listas públicas de inscritos; incluir aviso de los 14 alérgenos en menús de cafetería.", bullet_style))

    # =========================================================================
    # SECCIÓN 1: FRONTEND - LAS 4 FUNCIONES PRINCIPALES
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. FRONTEND: Las 4 Funciones Principales de la Web Pública",
        "Especificación de los 4 módulos centrales que consultan los socios desde la portada (WEB_PUBLICA_CENTRO_MAYORES.html).",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "La portada del Frontend presenta al socio grandes baldosas táctiles con fotografía, icono, título claro y botón de entrada. "
        "Las <b>4 funciones principales de información del centro</b> son:",
        body_style
    ))

    f_data = [
        [Paragraph("Función / Módulo", t_head), Paragraph("Qué debe mostrar al socio", t_head), Paragraph("Datos obligatorios de cada ficha", t_head)],
        [
            Paragraph("<b>1. Excursiones y Viajes</b><br/><code>view-excursiones</code>", t_cell_b),
            Paragraph("Catálogo de viajes culturales de día completo, paseos y salidas programadas.", t_cell),
            Paragraph("Título, foto panorámica, fecha de salida, precio, plazas disponibles, hora/lugar de salida, calzado recomendado y cómo apuntarse en secretaría.", t_cell)
        ],
        [
            Paragraph("<b>2. Clases y Talleres</b><br/><code>view-talleres</code>", t_cell_b),
            Paragraph("Actividades formativas y de ocio (gimnasia suave, memoria, baile, costura, inglés, robótica e IA).", t_cell),
            Paragraph("Nombre del taller, días y horario semanal, aula o sala, nivel/requisitos y disponibilidad de plazas.", t_cell)
        ],
        [
            Paragraph("<b>3. Cafetería y Menú del Día</b><br/><code>view-menu</code>", t_cell_b),
            Paragraph("Menú semanal completo (lunes a viernes), desayunos y meriendas para socios.", t_cell),
            Paragraph("Primeros platos, segundos platos, postre/bebida, precio especial para socios, horario de cocina y aviso visible de <b>alérgenos</b>.", t_cell)
        ],
        [
            Paragraph("<b>4. Normas, Secretaría y Tablón</b><br/><code>view-normas</code>", t_cell_b),
            Paragraph("Información administrativa, avisos urgentes de última hora y normas de convivencia.", t_cell),
            Paragraph("Horario de apertura y atención de secretaría, requisitos para renovar el carné de socio, uso de salas y avisos destacados.", t_cell)
        ],
    ]
    story.append(styled_table(f_data, [120, 175, 220.27], c_emerald))
    story.append(Spacer(1, 10))

    story.append(Paragraph("4 Capacidades Obligatorias de Uso en Todo el Frontend", h2_style))
    story.append(Paragraph("1. <b>Navegación en 3 Niveles sin Pérdida:</b> Nivel 1 (Portada con baldosas) ➔ Nivel 2 (Listado de tarjetas de la sección) ➔ Nivel 3 (Ficha de detalle completa).", bullet_style))
    story.append(Paragraph("2. <b>Botón Gigante de Retorno:</b> En los Niveles 2 y 3 debe aparecer arriba siempre visible el botón <b>«⬅️ VOLVER ATRÁS»</b> para regresar sin usar las flechas pequeñas del navegador.", bullet_style))
    story.append(Paragraph("3. <b>Lectura en Voz Alta Inteligente (<code>es-ES</code>):</b> Botón <code>🔊 Escuchar</code> en portada y en cada ficha, usando <code>SpeechSynthesisUtterance</code> a velocidad pausada (<code>rate: 0.90</code>) para personas con baja visión.", bullet_style))
    story.append(Paragraph("4. <b>Control de Tamaño de Letra y Adaptación Móvil:</b> Selector de tamaño sénior (<code>20px</code>, <code>24px</code>, <code>28px</code>) y diseño responsive a una columna en teléfono móvil.", bullet_style))

    # =========================================================================
    # SECCIÓN 2: FRONTEND PLUS - RINCÓN DE AYUDA CON NOTEBOOKLM
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. FRONTEND (PLUS): Ayudas con Vídeos y Locuciones de NotebookLM",
        "Ampliación multimedia de la 5ª baldosa (Guías y Rincón de Ayuda) mediante locuciones y vídeos hechos con NLM.",
        bg_hex='#F5F3FF', border_hex='#6D28D9'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "El apartado <b>💡 Guías y Rincón de Ayuda</b> (<code>view-guias</code>) resuelve dudas prácticas de los mayores "
        "(pedir cita médica por móvil, banca fácil, evitar estafas en WhatsApp o aprender a usar esta propia web). "
        "Como <b>plus oficial</b>, cada ayuda incorpora <b>locuciones de audio y vídeos explicativos creados con NotebookLM (NLM)</b>:",
        body_style
    ))
    story.append(Spacer(1, 4))

    nlm_data = [
        [Paragraph("Formato en la Ficha de Ayuda", t_head), Paragraph("Cómo se genera con NotebookLM (NLM)", t_head), Paragraph("Cómo lo ve y usa el socio en el Frontend", t_head)],
        [
            Paragraph("<b>1. Guía Escrita Paso a Paso</b>", t_cell_b),
            Paragraph("Fuente base redactada con lenguaje claro y frases cortas (sin tecnicismos).", t_cell),
            Paragraph("Texto grande, pasos numerados (1, 2, 3) y lectura en voz alta del navegador.", t_cell)
        ],
        [
            Paragraph("<b>2. Locución de Audio (Plus)</b>", t_cell_b),
            Paragraph("Generada con <i>Resumen de Audio</i> de NotebookLM (explicación hablada clara y cercana en español).", t_cell),
            Paragraph("Botón grande <b>«🎧 Escuchar Locución Explicativa»</b> con reproductor de audio integrado (Play / Pausa / Barra de progreso).", t_cell)
        ],
        [
            Paragraph("<b>3. Vídeo Corto NLM (Plus)</b>", t_cell_b),
            Paragraph("Generado con <i>Video Overview / Presentación narrada</i> de NotebookLM a partir de la guía oficial.", t_cell),
            Paragraph("Botón grande <b>«🎬 Ver Vídeo Paso a Paso (NLM)»</b> que reproduce el vídeo limpio dentro de la propia ficha.", t_cell)
        ],
    ]
    story.append(styled_table(nlm_data, [125, 195, 195.27], c_purple))
    story.append(Spacer(1, 10))

    story.append(make_callout(
        "💡 Ventaja Pedagógica para el Centro de Mayores",
        "Muchos socios se bloquean leyendo instrucciones largas en una pantalla pequeña. Al combinar la <b>guía visual</b>, "
        "la <b>locución narrada</b> (para escucharla mientras practican con su móvil) y el <b>vídeo explicativo hecho con NotebookLM</b>, "
        "cualquier persona mayor puede resolver dudas cotidianas de forma autónoma sin depender de un familiar.",
        bg_hex='#F5F3FF', border_hex='#6D28D9'
    ))

    # =========================================================================
    # SECCIÓN 3: BACKEND - GESTIÓN DE CONTENIDOS, TV Y ESTADÍSTICAS
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "3. BACKEND: Panel de Gestión, Pantalla TV y Estadísticas",
        "Especificación de las herramientas internas de administración y redacción (GESTOR_CONTENIDOS_BACKEND.html).",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "El Backend es la «trastienda» privada donde los alumnos redactores, el profesor o el personal de secretaría crean y revisan "
        "todo lo que luego aparece en el Frontend y en la Televisión del Vestíbulo. Consta de <b>3 módulos principales</b>:",
        body_style
    ))

    be_data = [
        [Paragraph("Pestaña / Módulo", t_head), Paragraph("Requisitos Funcionales que Debe Cumplir", t_head)],
        [
            Paragraph("<b>1. Editor Web Pública</b>", t_cell_b),
            Paragraph(
                "• <b>Selector de Área:</b> Excursiones, Talleres, Cafetería, Normas y Guías/Ayudas NLM.<br/>"
                "• <b>Formulario Guiado:</b> Título, Fecha, Precio/Plazas, Descripción, Etiqueta informativa y campos opcionales de <b>URL/archivo de Locución y Vídeo NLM</b> cuando el área sea Guías.<br/>"
                "• <b>Botón Mágico <code>🪄 Pulir con Gemini</code>:</b> Convierte notas breves escritas por el alumno en un texto cordial, ordenado y sin faltas.<br/>"
                "• <b>Vista Previa en Tiempo Real:</b> Columna derecha que muestra exactamente cómo quedará la tarjeta en la web.<br/>"
                "• <b>Flujo de Publicación:</b> Botón <i>Guardar como Borrador</i> (pasa a la Bandeja de Revisión del Administrador para aprobar con <code>✓ Aprobar</code>) y botón <i>Guardar y Publicar</i>.",
                t_cell
            )
        ],
        [
            Paragraph("<b>2. Editor de Pantalla TV</b><br/><code>PANTALLA_TV_VESTIBULO</code>", t_cell_b),
            Paragraph(
                "• Alta, edición y borrado de diapositivas para la televisión de la entrada (1920x1080 px).<br/>"
                "• Rotación automática cada <b>12 segundos</b> (Menú del día, Próxima excursión, Avisos) y reloj digital visible.",
                t_cell
            )
        ],
        [
            Paragraph("<b>3. Estadísticas y Aula Limpia</b>", t_cell_b),
            Paragraph(
                "• Contadores reales de uso: reparto por dispositivo (Móvil / Tablet / PC), evolución de visitas y ranking de secciones más consultadas.<br/>"
                "• Botón rojo <b><code>🗑️ Vaciar Datos (Aula Limpia)</code></b> con confirmación para reiniciar las pruebas de clase.",
                t_cell
            )
        ],
        [
            Paragraph("<b>4. Rincón de Juegos y Multimedia (Grupo 4)</b>", t_cell_b),
            Paragraph(
                "• <b>Rincón de Juegos (dentro de la web, sin descargas HTML):</b> Ajedrez, Damas y los nuevos juegos que creen y suban los alumnos (Cuatro en Raya, Tres en Raya, Memoria, Trivial, etc.) con modo Máquina y/o 6 Mesas en Remoto (MQTT) y nombre del autor.<br/>"
                "• <b>Multimedia invisible al visitante:</b> Postales Musicales (MP4 30 s · Google Flow), Radio Mensual del Centro (MP3 · NotebookLM), guías/infografías PDF, fotos restauradas y explicadores animados HTML.<br/>"
                "• <b>Persistencia sin servidor:</b> Exportar/Importar <code>web_data.json</code> y flujo <i>Borrador → Publicado</i> revisado por el profesor.",
                t_cell
            )
        ],
    ]
    story.append(styled_table(be_data, [140, 375.27], c_blue))

    # =========================================================================
    # SECCIÓN 4: DINÁMICA EN 3 FASES Y REPARTO DE TRABAJO
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "4. Dinámica en 3 Fases y Reparto de Trabajo",
        "Cómo participa toda la clase en los requisitos y en la carga de datos, y qué construye el grupo avanzado con Antigravity.",
        bg_hex='#F1F5F9', border_hex='#0F172A'
    ))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "🔄 Las 3 Fases del Proyecto (Toda la Clase + Grupo Avanzado)",
        "<b>• Fase 1 — Definición de Requisitos (Toda la clase):</b> Participan todos los alumnos desde cero para consensuar qué necesita la web del centro, guiados por el profesor hacia esta especificación.<br/>"
        "<b>• Fase 2 — Construcción Técnica (Solo Grupo Avanzado con Antigravity en su PC):</b> Los alumnos que instalan Antigravity en su ordenador desarrollan los módulos de Frontend y Backend a partir de este documento.<br/>"
        "<b>• Fase 3 — Carga de Contenidos en el Backend y Prueba en Frontend (De nuevo TODA la clase):</b> Se forman grupos mixtos (1 líder que desarrolló ese bloque + 1 o 2 alumnos que no programaron) para rellenar los datos reales en el Backend (excursiones, talleres, menús, guías NLM) y verlos publicados al instante en el Frontend.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    rep_data = [
        [Paragraph("Bloque / Rol", t_head), Paragraph("Fase 2: Qué construye el Líder (Antigravity PC)", t_head), Paragraph("Fase 3: Qué rellena su grupo en el Backend (Toda la clase)", t_head)],
        [
            Paragraph("<b>Frontend · Módulos 1–4</b>", t_cell_b),
            Paragraph("Las 4 secciones (Excursiones, Talleres, Cafetería, Normas) con tarjetas, detalle, botón Volver y voz.", t_cell),
            Paragraph("El grupo liderado por el desarrollador da de alta viajes, talleres, menús y avisos reales y comprueba la Web Pública.", t_cell)
        ],
        [
            Paragraph("<b>Frontend · Plus Ayudas NLM</b>", t_cell_b),
            Paragraph("Rincón de Ayuda integrando guía escrita + reproductor de <b>Locución</b> + reproductor de <b>Vídeo NotebookLM</b>.", t_cell),
            Paragraph("El grupo sube guías ciudadanas reales con su locución y vídeo de NotebookLM y prueba la reproducción.", t_cell)
        ],
        [
            Paragraph("<b>Backend · Contenidos y TV</b>", t_cell_b),
            Paragraph("Editor con botón Gemini, vista previa, bandeja de aprobación, editor de Pantalla TV y estadísticas.", t_cell),
            Paragraph("El grupo pule textos con Gemini, aprueba borradores y configura las diapositivas de la TV del vestíbulo.", t_cell)
        ],
    ]
    story.append(styled_table(rep_data, [115, 200, 200.27], c_navy))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "✅ Prueba Final Cruzada en Clase (Criterio de Aprobado)",
        "1. <b>Desde el Backend:</b> Crear un aviso nuevo en un grupo mixto, pulirlo con Gemini y publicarlo.<br/>"
        "2. <b>Desde el Frontend:</b> Abrir la Web Pública, verificar que aparece el aviso nuevo, probar la lectura por voz en español y reproducir una ayuda con vídeo y locución de NotebookLM.",
        bg_hex='#ECFDF5', border_hex='#059669'
    ))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
