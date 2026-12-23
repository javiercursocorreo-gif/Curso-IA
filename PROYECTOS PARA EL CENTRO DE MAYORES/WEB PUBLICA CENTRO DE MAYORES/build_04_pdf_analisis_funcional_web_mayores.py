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
PDF_OUT = os.path.join(BASE_DIR, "04_ANALISIS_FUNCIONAL_DETALLADO_WEB_MAYORES.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Análisis Funcional Detallado: Web del Centro de Mayores (Pantallas y Campos)",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_purple = colors.HexColor('#6D28D9')
    c_amber = colors.HexColor('#B45309')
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
        fontSize=9.3, leading=12.8, textColor=c_slate, spaceAfter=4.5
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=3
    )
    box_title_style = ParagraphStyle(
        'BoxTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=9.8, leading=13, textColor=c_navy, spaceAfter=2.5
    )
    t_head = ParagraphStyle(
        'TH', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.5, leading=11.2, textColor=colors.white
    )
    t_cell = ParagraphStyle(
        'TC', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.3, leading=11.6, textColor=c_slate
    )
    t_cell_b = ParagraphStyle(
        'TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.3, leading=11.6, textColor=c_navy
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
            ('TOPPADDING', (0, 0), (-1, -1), 4.8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4.8),
            ('LEFTPADDING', (0, 0), (-1, -1), 6),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        return tbl

    story = []

    # =========================================================================
    # PORTADA: VISIÓN FUNCIONAL Y MAPA DE PANTALLAS
    # =========================================================================
    story.append(Paragraph("Análisis Funcional Detallado: Web del Centro de Mayores", title_style))
    story.append(Paragraph(
        "<b>Especificación Pantalla a Pantalla, Diseño Visual y Campos Exactos</b><br/>"
        "Documento técnico-funcional para el grupo de desarrollo (Antigravity en PC), basado en los prototipos "
        "<code>WEB_PUBLICA_CENTRO_MAYORES.html</code>, <code>GESTOR_CONTENIDOS_BACKEND.html</code> y "
        "<code>PANTALLA_TV_VESTIBULO.html</code>, más la ampliación multimedia de NotebookLM (NLM).",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_blue, spaceBefore=0, spaceAfter=8))

    story.append(make_callout(
        "🧩 Relación con los Formularios de Clase (Cuestionarios)",
        "Este documento es la <b>partitura funcional completa</b>. En la Fase 1 en clase, los alumnos usan "
        "<code>CUESTIONARIO_REQUISITOS_FRONTEND.html</code> y <code>CUESTIONARIO_REQUISITOS_BACKEND.html</code> "
        "como embudo guiado para ir eligiendo estas mismas pantallas y campos. Al iniciar la Fase 2, se entrega este "
        "análisis detallado al equipo desarrollador para construir cada pantalla con exactitud.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Mapa Completo de Pantallas del Sistema (6 Vistas)", h2_style))
    map_data = [
        [Paragraph("ID / Archivo", t_head), Paragraph("Nombre de la Pantalla", t_head), Paragraph("Rol y Conexión de Datos", t_head)],
        [Paragraph("<b>FE-01</b><br/><code>view-home</code>", t_cell_b), Paragraph("Portada Web Pública", t_cell), Paragraph("5 baldosas gigantes (4 funciones + Rincón de Ayuda NLM) y barra superior.", t_cell)],
        [Paragraph("<b>FE-02</b><br/><code>view-&lt;area&gt;</code>", t_cell_b), Paragraph("Listado de Sección", t_cell), Paragraph("Tarjetas resumidas de cada área + carga dinámica desde <code>localStorage</code>.", t_cell)],
        [Paragraph("<b>FE-03</b><br/><code>view-detail</code>", t_cell_b), Paragraph("Ficha de Detalle + Ayuda NLM", t_cell), Paragraph("Foto panorámica, metadatos, cuerpo completo, voz, impresión y vídeo/audio NLM.", t_cell)],
        [Paragraph("<b>TV-01</b><br/><code>PANTALLA_TV</code>", t_cell_b), Paragraph("Emisión Smart TV Vestíbulo", t_cell), Paragraph("Carrusel automático 16:9 (rotación 6–12 s) + reloj digital permanente.", t_cell)],
        [Paragraph("<b>BE-01</b><br/><code>viewEditor</code>", t_cell_b), Paragraph("Backend: Editor Web Pública", t_cell), Paragraph("Formulario guiado, botón <code>🪄 Pulir con Gemini</code>, vista previa y bandeja.", t_cell)],
        [Paragraph("<b>BE-02 / BE-03</b><br/><code>viewTv / viewStats</code>", t_cell_b), Paragraph("Backend: Editor TV y Estadísticas", t_cell), Paragraph("Gestión de slides 16:9, KPIs de uso, dispositivos y botón <i>Aula Limpia</i>.", t_cell)],
    ]
    story.append(styled_table(map_data, [105, 155, 255.27], c_navy))

    # =========================================================================
    # SECCIÓN 1: FRONTEND FE-01 (PORTADA Y CABECERA GLOBAL)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. FRONTEND (FE-01): Portada y Cabecera Global (view-home)",
        "Diseño ergonómico para mayores (+65), controles de cabecera y estructura de las baldosas gigantes.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 7))

    story.append(Paragraph("Cabecera Institucional (`top-header`) y Barra de Retorno (`backBar`)", h2_style))
    fe01_head = [
        [Paragraph("Elemento / ID", t_head), Paragraph("Tipo y Diseño", t_head), Paragraph("Comportamiento Funcional", t_head)],
        [Paragraph("<code>brand-title</code>", t_cell_b), Paragraph("Título H1: <code>🏛️ Centro de Mayores</code>", t_cell), Paragraph("Visible siempre arriba. Fondo blanco, alto contraste <code>#0f172a</code>.", t_cell)],
        [Paragraph("<code>brand-subtitle</code>", t_cell_b), Paragraph("Subtítulo institucional", t_cell), Paragraph("Texto: <i>Tablón Digital Oficial • Madrid</i>.", t_cell)],
        [Paragraph("Botón Gestor", t_cell_b), Paragraph("Enlace botón naranja suave", t_cell), Paragraph("<code>✍️ Abrir Gestor (Backend) ➔</code> (abre el panel de redacción en nueva pestaña).", t_cell)],
        [Paragraph("<code>backBar</code>", t_cell_b), Paragraph("Botón gigante (<code>btn-back-giant</code>)", t_cell), Paragraph("Oculto en portada; siempre visible en FE-02 y FE-03: <code>⬅️ VOLVER ATRÁS</code> (ejecuta <code>goBack()</code>).", t_cell)],
    ]
    story.append(styled_table(fe01_head, [105, 155, 255.27], c_emerald))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Cuadrícula de Baldosas Gigantes (`grid-giant-buttons`)", h2_style))
    tiles_data = [
        [Paragraph("Orden / Función", t_head), Paragraph("Clase CSS y Color", t_head), Paragraph("Contenido Exacto de la Baldosa", t_head)],
        [Paragraph("<b>1. Excursiones y Viajes</b>", t_cell_b), Paragraph("<code>card-excursiones</code><br/>Verde <code>#0d7a57</code>", t_cell), Paragraph("Foto banner + <code>🚌</code> + Título + Resumen (viajes, fechas, precios, plazas) + <code>Entrar a Excursiones ➔</code>.", t_cell)],
        [Paragraph("<b>2. Clases y Talleres</b>", t_cell_b), Paragraph("<code>card-talleres</code><br/>Naranja <code>#c05621</code>", t_cell), Paragraph("Foto banner + <code>🎨</code> + Título + Resumen (gimnasia, memoria, baile, IA) + <code>Ver Talleres ➔</code>.", t_cell)],
        [Paragraph("<b>3. Cafetería y Menús</b>", t_cell_b), Paragraph("<code>card-menu</code><br/>Granate <code>#9b2c2c</code>", t_cell), Paragraph("Foto banner + <code>☕</code> + Título + Resumen (menú del día, precios socios) + <code>Ver Menú de Hoy ➔</code>.", t_cell)],
        [Paragraph("<b>4. Normas y Secretaría</b>", t_cell_b), Paragraph("<code>card-normas</code><br/>Azul <code>#1e3a8a</code>", t_cell), Paragraph("Foto banner + <code>📜</code> + Título + Resumen (horarios, carné, convivencia) + <code>Consultar Normas ➔</code>.", t_cell)],
        [Paragraph("<b>5. Guías y Ayuda (PLUS)</b>", t_cell_b), Paragraph("<code>card-guias</code><br/>Morado <code>#5b21b6</code>", t_cell), Paragraph("Foto banner + <code>💡</code> + Título + Resumen (cita médica, banca, estafas + <b>vídeos/locuciones NLM</b>) + <code>Ver Guías ➔</code>.", t_cell)],
    ]
    story.append(styled_table(tiles_data, [120, 125, 270.27], c_emerald))

    # =========================================================================
    # SECCIÓN 2: FRONTEND FE-02 / FE-03 (SECCIONES, DETALLE Y PLUS NLM)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. FRONTEND (FE-02 y FE-03): Listado de Sección, Detalle y Plus NLM",
        "Estructura de tarjetas horizontales, campos de la ficha completa y reproductor de vídeos y locuciones NotebookLM.",
        bg_hex='#F5F3FF', border_hex='#6D28D9'
    ))
    story.append(Spacer(1, 7))

    story.append(Paragraph("FE-02: Pantalla de Sección (`view-excursiones`, `view-talleres`, `view-menu`, `view-normas`, `view-guias`)", h2_style))
    story.append(Paragraph("• <b>Tarjetas Horizontales (<code>subitem-card</code>):</b> Miniatura cuadrada de <code>95px</code> a la izquierda, título <code>&lt;h3&gt;</code>, resumen breve en 2 líneas y flecha <code>➔</code> a la derecha.", bullet_style))
    story.append(Paragraph("• <b>Carga Dinámica (<code>loadDynamicNewsFromStorage()</code>):</b> Al abrirse, lee <code>localStorage['centro_mayores_noticias_v1']</code> y añade automáticamente las noticias publicadas desde el Backend al principio de su sección correspondiente.", bullet_style))
    story.append(Spacer(1, 5))

    story.append(Paragraph("FE-03: Pantalla de Ficha de Detalle (`view-detail`)", h2_style))
    fe03_data = [
        [Paragraph("Campo / ID", t_head), Paragraph("Origen del Dato", t_head), Paragraph("Diseño y Regla de Visualización", t_head)],
        [Paragraph("<code>detailBannerImg</code>", t_cell_b), Paragraph("Campo imagen noticia", t_cell), Paragraph("Imagen panorámica superior de <code>260px</code> de alto (<code>180px</code> en móvil), bordes redondeados <code>18px</code>.", t_cell)],
        [Paragraph("<code>detailBadge</code>", t_cell_b), Paragraph("Área + Etiqueta", t_cell), Paragraph("Pastilla de color temático (ej. <code>🚌 Excursiones • Salida Oficial</code>).", t_cell)],
        [Paragraph("<code>detailTitle</code>", t_cell_b), Paragraph("Título del aviso", t_cell), Paragraph("Encabezado H2 grande y negrita de alto contraste.", t_cell)],
        [Paragraph("<code>detailMeta</code>", t_cell_b), Paragraph("Fecha + Precio + Plazas", t_cell), Paragraph("Caja destacada con iconos: <code>📅 Fecha | ⏰ Salida | 💶 Precio | 📍 Plazas</code>.", t_cell)],
        [Paragraph("<code>detailBody</code>", t_cell_b), Paragraph("Cuerpo enriquecido", t_cell), Paragraph("Párrafos y listas claras con letra sénior (<code>20px / 24px / 28px</code>). En Cafetería incluye aviso de alérgenos.", t_cell)],
        [Paragraph("<b>PLUS NLM</b><br/>(Solo en Guías)", t_cell_b), Paragraph("Campos Audio/Vídeo NLM", t_cell), Paragraph("<b>1.</b> Botón/Reproductor <code>🎧 Escuchar Locución (NLM)</code>.<br/><b>2.</b> Reproductor embebido <code>🎬 Ver Vídeo Paso a Paso (NLM)</code>.", t_cell)],
        [Paragraph("<code>detail-tools</code>", t_cell_b), Paragraph("Barra fija inferior", t_cell), Paragraph("3 botones grandes: <code>🔊 Escuchar en Voz Alta</code> (<code>speakText()</code>, <code>es-ES</code>, <code>rate 0.90</code>), <code>🖨️ Imprimir Folio</code> y <code>⬅️ Volver</code>.", t_cell)],
    ]
    story.append(styled_table(fe03_data, [105, 125, 285.27], c_purple))

    # =========================================================================
    # SECCIÓN 3: CANAL TV (TV-01) Y BACKEND EDITOR WEB (BE-01)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "3. CANAL TV (TV-01) y BACKEND Editor Web (BE-01)",
        "Campos exactos de la pantalla del vestíbulo y del formulario de redacción con asistente Gemini.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 7))

    story.append(Paragraph("TV-01: Pantalla del Vestíbulo (`PANTALLA_TV_VESTIBULO.html`)", h2_style))
    story.append(Paragraph("• <b>Formato:</b> 16:9 a pantalla completa (1920x1080 px), sin scroll ni botones interactivos, legible a 3–5 metros.", bullet_style))
    story.append(Paragraph("• <b>Campos en pantalla:</b> Reloj digital superior (<code>clockTime</code>, <code>clockDate</code>), columna izquierda con foto gigante (<code>slideImg</code>) y etiqueta (<code>slideBadge</code>), columna derecha con título gigante (<code>slideTitle</code>), subtítulo destacado (<code>slideMeta</code>), texto breve (<code>slideBody</code>) y pie fijo (<i>Información e inscripciones en Secretaría</i>).", bullet_style))
    story.append(Spacer(1, 5))

    story.append(Paragraph("BE-01: Formulario de Redacción Web (`viewEditor` en `GESTOR_CONTENIDOS_BACKEND.html`)", h2_style))
    be01_data = [
        [Paragraph("Campo / ID", t_head), Paragraph("Tipo de Control", t_head), Paragraph("Función y Validación", t_head)],
        [Paragraph("<code>teams-grid</code>", t_cell_b), Paragraph("5 botones de Área", t_cell), Paragraph("Selecciona área activa (<code>excursiones</code>, <code>talleres</code>, <code>menu</code>, <code>normas</code>, <code>guias</code>) y cambia color/título.", t_cell)],
        [Paragraph("<code>inpTitle</code>", t_cell_b), Paragraph("Input texto", t_cell), Paragraph("Título del anuncio o viaje. Actualiza <code>mockupTitle</code> en tiempo real (<code>oninput</code>).", t_cell)],
        [Paragraph("<code>inpDate</code>", t_cell_b), Paragraph("Input texto", t_cell), Paragraph("Fecha de salida o aplicación. Actualiza <code>mockupMeta</code> en tiempo real.", t_cell)],
        [Paragraph("<code>inpPrice</code>", t_cell_b), Paragraph("Input texto", t_cell), Paragraph("Precio o plazas disponibles. Se concatena en <code>mockupMeta</code>.", t_cell)],
        [Paragraph("<code>inpBody</code>", t_cell_b), Paragraph("Textarea + Botón IA", t_cell), Paragraph("Descripción completa. Incluye botón morado <code>🪄 Pulir con Gemini</code> (<code>enhanceWithGemini()</code>).", t_cell)],
        [Paragraph("<code>inpCategoryTag</code>", t_cell_b), Paragraph("Input texto", t_cell), Paragraph("Etiqueta informativa breve (ej. <i>Plazas Limitadas • Autobús Climatizado</i>).", t_cell)],
        [Paragraph("<b>Campos NLM</b><br/>(Nuevos en Guías)", t_cell_b), Paragraph("2 Inputs URL/Archivo", t_cell), Paragraph("<code>inpNlmAudio</code> (Locución MP3/WAV de NotebookLM) e <code>inpNlmVideo</code> (Vídeo explicativo NLM). Visibles al elegir área <i>Guías</i>.", t_cell)],
        [Paragraph("Acciones + Bandeja", t_cell_b), Paragraph("Botones + <code>admin-inbox</code>", t_cell), Paragraph("<code>🚀 Guardar y Publicar</code> (<code>publishItem()</code>), <code>💾 Guardar Borrador</code> (<code>saveAsDraft()</code>) y botón <code>✓ Aprobar</code>.", t_cell)],
    ]
    story.append(styled_table(be01_data, [105, 115, 295.27], c_blue))

    # =========================================================================
    # SECCIÓN 4: BACKEND EDITOR TV (BE-02), ESTADÍSTICAS (BE-03) Y PLAN NAVIDAD
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "4. BACKEND: Editor TV (BE-02), Estadísticas (BE-03) y Cierre Navidad",
        "Campos del editor de diapositivas 16:9, métricas de telemetría y hoja de depuración prevista para Navidad.",
        bg_hex='#F1F5F9', border_hex='#0F172A'
    ))
    story.append(Spacer(1, 7))

    story.append(Paragraph("BE-02: Editor de Pantalla TV (`viewTv` · Formulario `tvSlideForm`)", h2_style))
    be02_data = [
        [Paragraph("Campo / ID", t_head), Paragraph("Tipo de Control", t_head), Paragraph("Función en el Simulador 16:9 y TV Real", t_head)],
        [Paragraph("<code>tvInpBadge</code>", t_cell_b), Paragraph("Select (6 opciones)", t_cell), Paragraph("Excursión, Menú Cafetería, Taller Tecnológico, Gimnasia/Pilates, Secretaría, Ayuda y Salud.", t_cell)],
        [Paragraph("<code>tvInpTitle</code>", t_cell_b), Paragraph("Input texto", t_cell), Paragraph("Título gigante de la diapositiva (sincronizado con <code>tvMockTitle</code>).", t_cell)],
        [Paragraph("<code>tvInpMeta</code>", t_cell_b), Paragraph("Input texto", t_cell), Paragraph("Subtítulo destacado con fecha, hora y precio (<code>tvMockMeta</code>).", t_cell)],
        [Paragraph("<code>tvInpBody</code>", t_cell_b), Paragraph("Textarea", t_cell), Paragraph("Texto resumido para lectura rápida a 3–5 metros (<code>tvMockBody</code>).", t_cell)],
        [Paragraph("<code>tvInpImgSelect</code> / <code>tvInpImg</code>", t_cell_b), Paragraph("Select + Input URL", t_cell), Paragraph("Galería preseleccionada de fotos HD o URL personalizada (<code>tvMockImg</code>).", t_cell)],
        [Paragraph("<code>tvInpDuration</code>", t_cell_b), Paragraph("Select (6 / 8 / 12 s)", t_cell), Paragraph("Tiempo de permanencia en el carrusel automático de la TV.", t_cell)],
        [Paragraph("Lista y Acciones", t_cell_b), Paragraph("<code>tvSlidesListContainer</code>", t_cell), Paragraph("Botones <code>💾 Guardar Diapositiva</code>, <code>➕ Crear Nueva</code> y clic en carrusel para editar/borrar.", t_cell)],
    ]
    story.append(styled_table(be02_data, [120, 115, 280.27], c_navy))
    story.append(Spacer(1, 7))

    story.append(Paragraph("BE-03: Estadísticas (`viewStats`) y Modo Aula Limpia", h2_style))
    story.append(Paragraph("• <b>4 Tarjetas KPI:</b> <code>kpiToday</code> (Visitas Hoy), <code>kpiMonth</code> (Visitas Este Mes), <code>kpiYear</code> (Total Año) y <code>kpiVoice</code> (Lecturas por Voz activas).", bullet_style))
    story.append(Paragraph("• <b>Gráficos de Uso:</b> Reparto por dispositivo (Móvil / Tablet / Ordenador) y ranking de secciones más consultadas.", bullet_style))
    story.append(Paragraph("• <b>Botón Rojo Superior:</b> <code>🗑️ Vaciar Datos (Aula Limpia)</code> (<code>resetClassroomDatabase()</code>) para reiniciar datos de prueba.", bullet_style))
    story.append(Spacer(1, 6))

    story.append(make_callout(
        "🎄 Revisión Navidad — Módulo Grupo 4 (Look & Feel de Baldosas)",
        "Se mantiene el diseño oficial de <b>baldosas grandes accesibles</b> y se añaden 2 módulos con persistencia JSON (<code>web_data.json</code>, sin descargas HTML):<br/>"
        "1. <b>Rincón de Juegos (FE-JUE / BE-JUE):</b> Alta de juegos creados por los alumnos (título, descripción, archivo Máquina y/o 6 Mesas MQTT, autor y estado Borrador/Publicado) junto a Ajedrez y Damas.<br/>"
        "2. <b>Multimedia del Centro (FE-MUL / BE-MUL):</b> Alta y publicación de Postales Musicales (MP4 30 s · Flow), Radio del Centro (MP3 · NotebookLM), guías PDF, fotos restauradas y explicadores animados HTML.<br/>"
        "3. <b>Depuración Backend:</b> Validación CRUD completa (crear, editar, borrar, aprobar borradores) y sincronización Frontend ↔ Backend ↔ Smart TV mediante Exportar/Importar <code>web_data.json</code>.",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
