# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_OUT = os.path.join(BASE_DIR, "04_ANALISIS_FUNCIONAL_DETALLADO_WEB_MAYORES.pdf")
CONTENT_WIDTH = 515.27


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=36,
        bottomMargin=36,
        title="Análisis Funcional Detallado v2: Web Centro de Mayores Santa Eugenia",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_purple = colors.HexColor('#6D28D9')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle('TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
                                 fontSize=17.5, leading=21.5, textColor=c_navy, spaceAfter=4, alignment=0)
    subtitle_style = ParagraphStyle('SubMain', parent=styles['Normal'], fontName='Helvetica',
                                    fontSize=9.4, leading=13, textColor=c_muted, spaceAfter=8)
    sec_title_style = ParagraphStyle('SecTitle', parent=styles['Heading1'], fontName='Helvetica-Bold',
                                     fontSize=13, leading=16.5, textColor=c_navy, spaceAfter=2)
    sec_sub_style = ParagraphStyle('SecSub', parent=styles['Normal'], fontName='Helvetica',
                                   fontSize=8.6, leading=11.5, textColor=c_slate, spaceAfter=0)
    body_style = ParagraphStyle('BodyCustom', parent=styles['Normal'], fontName='Helvetica',
                                fontSize=9.1, leading=12.4, textColor=c_slate, spaceAfter=4)
    t_head = ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold',
                            fontSize=8.4, leading=11.2, textColor=colors.white)
    t_cell = ParagraphStyle('TC', parent=styles['Normal'], fontName='Helvetica',
                            fontSize=8.2, leading=11.5, textColor=c_slate)
    t_cell_b = ParagraphStyle('TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
                              fontSize=8.2, leading=11.5, textColor=c_navy)

    def banner(title_txt, sub_txt, bg_hex='#EFF6FF', border_hex='#1D4ED8'):
        tbl = Table([[[Paragraph(title_txt, sec_title_style), Paragraph(sub_txt, sec_sub_style)]]], colWidths=[CONTENT_WIDTH])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ('LINEBEFORE', (0, 0), (0, -1), 4.5, colors.HexColor(border_hex)),
            ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('LEFTPADDING', (0, 0), (-1, -1), 11), ('RIGHTPADDING', (0, 0), (-1, -1), 11),
        ]))
        return tbl

    def table_styled(data, widths, head_color):
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), head_color),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
            ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ]))
        return t

    story = []
    story.append(Paragraph("Análisis Funcional Detallado · v2", title_style))
    story.append(Paragraph(
        "<b>Web del Centro de Mayores Santa Eugenia</b> · Mapa real de pantallas, campos, flujos y contrato JSON (29/12/2026)",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_blue, spaceAfter=10))

    story.append(banner(
        "1. Flujo Extremo a Extremo (End-to-End)",
        "Desde la propuesta en clase hasta la publicación verificada en GitHub Pages.",
        '#EFF6FF', '#1D4ED8'
    ))
    story.append(Spacer(1, 6))
    flujo = [
        [Paragraph("Paso", t_head), Paragraph("Actor y Herramienta", t_head), Paragraph("Entrada → Salida Exacta", t_head)],
        [Paragraph("<b>1</b>", t_cell_b), Paragraph("Alumnos en clase<br/><code>15_FORMULARIO_...html</code>", t_cell), Paragraph("Eligen sección, rellenan texto, PIN de clase y casilla RGPD → <code>POST text/plain</code> a <code>doPost</code>.", t_cell)],
        [Paragraph("<b>2</b>", t_cell_b), Paragraph("Google Apps Script<br/><code>15_APPS_SCRIPT_CODE.gs</code>", t_cell), Paragraph("Valida honeypot, ≥3 s, RGPD, <code>PIN_AULA</code>, 100/h, <code>LockService</code> y anti-fórmulas → añade fila en hoja <code>Entradas</code>.", t_cell)],
        [Paragraph("<b>3</b>", t_cell_b), Paragraph("2–3 Constructores<br/>(Google Sheet <i>Lector</i> + Antigravity)", t_cell), Paragraph("Leen filas nuevas, generan ficha + imagen 16:9 + <code>entrega.json</code> → suben <b>solo a su repo aislado</b> y avisan en Classroom.", t_cell)],
        [Paragraph("<b>4</b>", t_cell_b), Paragraph("Profesor + Antigravity Maestro<br/>(<code>Curso-IA</code> + <code>05B</code>)", t_cell), Paragraph("Descarga, audita (Neon si procede), añade en <code>datos/web_data.json</code> como <code>borrador</code> → revisión en <code>05B</code> → <i>Aprobar y Publicar</i> + <code>git push</code>.", t_cell)],
    ]
    story.append(table_styled(flujo, [34, 165, 316.27], c_blue))
    story.append(Spacer(1, 9))

    story.append(banner(
        "2. Inventario de Pantallas del Frontend (05)",
        "Pantallas activas, controles de accesibilidad y comportamiento real en móvil y ordenador.",
        '#ECFDF5', '#047857'
    ))
    story.append(Spacer(1, 6))
    fe = [
        [Paragraph("ID / Vista", t_head), Paragraph("Contenido", t_head), Paragraph("Interacción y Detalles Técnicos", t_head)],
        [Paragraph("<b>view-home</b>", t_cell_b), Paragraph("7 baldosas grandes con foto", t_cell), Paragraph("Excursiones, Talleres, Cafetería, Normas, Guías, Rincón de Juegos, Radio y Postales. Cabecera con <code>A−/A+</code> y <code>Modo oscuro</code>.", t_cell)],
        [Paragraph("<b>view-excursiones</b><br/><b>view-talleres</b><br/><b>view-normas</b><br/><b>view-guias</b>", t_cell_b), Paragraph("Listados por categoría", t_cell), Paragraph("Las noticias extra de <code>web_data.json</code> (<code>publicado</code>) se insertan <b>arriba</b> del listado con <code>role=\"button\"</code>, <code>tabindex=\"0\"</code> y <code>loading=\"lazy\"</code>.", t_cell)],
        [Paragraph("<b>view-menu</b>", t_cell_b), Paragraph("Cafetería L–D y desayunos", t_cell), Paragraph("Título dinámico por fecha actual (<code>updateDynamicCafeteriaMenus</code>) + botón inferior <i>Ver Menús de Todo el Mes</i> + aviso de 14 alérgenos.", t_cell)],
        [Paragraph("<b>view-juegos</b>", t_cell_b), Paragraph("Rincón de Juegos", t_cell), Paragraph("Renderiza <code>activeWebData.juegos</code> publicados con <code>safeUrl()</code>. Enlaces a modo 1J y 6 Mesas remoto.", t_cell)],
        [Paragraph("<b>view-multimedia</b>", t_cell_b), Paragraph("Radio y Postales", t_cell), Paragraph("Filtros por tipo (Radio MP3, Postal MP4, Guía PDF, Explicador). Oculta borradores sin URL.", t_cell)],
        [Paragraph("<b>view-detail</b>", t_cell_b), Paragraph("Ficha detalle + Voz", t_cell), Paragraph("Lectura en voz alta (<code>es-ES</code>, <code>0.82</code>, pausas reales, horas sin <code>:</code>, incluye <code>detailMeta</code>). Botón imprimir oculto en móvil (≤ 768 px).", t_cell)],
    ]
    story.append(table_styled(fe, [105, 130, 280.27], c_emerald))

    story.append(PageBreak())
    story.append(banner(
        "3. Pantallas del Panel de Gestión (05B)",
        "Solo 4 pestañas limpias, sin Smart TV y con sanitización completa XSS/safeUrl.",
        '#F5F3FF', '#6D28D9'
    ))
    story.append(Spacer(1, 6))
    be = [
        [Paragraph("Pestaña", t_head), Paragraph("Controles Activos", t_head), Paragraph("Regla Funcional", t_head)],
        [Paragraph("<b>1. Noticias y Secciones</b>", t_cell_b), Paragraph("Sección (5), Estado, Título, Fecha, Precio, Texto + <b>Varita mágica</b> (demo).", t_cell), Paragraph("Sin campo manual de URL de imagen. Lista derecha con <i>Aprobar y Publicar</i>, <i>Editar</i> y <i>Borrar</i>.", t_cell)],
        [Paragraph("<b>2. Rincón de Juegos</b>", t_cell_b), Paragraph("Solo catálogo a ancho completo (sin formulario izquierdo).", t_cell), Paragraph("Botones <i>👁️ Probar 1J</i>, <i>👥 Probar Remoto</i>, <i>✓ Aprobar y Publicar</i> / <i>Pasar a Borrador</i> y <i>🗑️</i>.", t_cell)],
        [Paragraph("<b>3. Radio y Postales</b>", t_cell_b), Paragraph("Solo catálogo a ancho completo (sin formulario izquierdo).", t_cell), Paragraph("Botones <i>👁️ Ver / Escuchar</i>, <i>✓ Aprobar y Publicar</i> / <i>Pasar a Borrador</i> y <i>🗑️</i>.", t_cell)],
        [Paragraph("<b>4. Estadísticas</b>", t_cell_b), Paragraph("KPIs locales + desglose por baldosa + Refrescar / Reiniciar.", t_cell), Paragraph("Etiquetado explícitamente como <i>Estadísticas de Demostración (locales de este dispositivo)</i>. Smart TV eliminada.", t_cell)],
        [Paragraph("<b>Barra superior</b>", t_cell_b), Paragraph("Abrir Web Pública, Datos de Prueba, Aula Limpia, desplegable <i>Copias de seguridad</i>.", t_cell), Paragraph("<i>Guardar copia de datos</i> (exporta <code>web_data.json</code>) y <i>Restaurar copia</i> (importa JSON) ocultos en desplegable.", t_cell)],
    ]
    story.append(table_styled(be, [110, 175, 230.27], c_purple))
    story.append(Spacer(1, 9))

    story.append(banner(
        "4. Contrato de Datos (web_data.json y entrega.json)",
        "Estructura JSON exacta que comparten el Frontend (05), el Backend (05B) y las entregas de los constructores.",
        '#EFF6FF', '#1D4ED8'
    ))
    story.append(Spacer(1, 6))
    schema = [
        [Paragraph("Objeto", t_head), Paragraph("Campos Obligatorios / Opcionales", t_head), Paragraph("Notas", t_head)],
        [Paragraph("<b>web_data.json</b> (raíz)", t_cell_b), Paragraph("<code>version</code>, <code>updatedAt</code>, <code>juegos[]</code>, <code>multimedia[]</code>, <code>noticiasExtra[]</code>", t_cell), Paragraph("Sin <code>tvSlides</code>. <code>updatedAt</code> se muestra en el pie de <code>05</code>.", t_cell)],
        [Paragraph("<b>juegos[]</b>", t_cell_b), Paragraph("<code>id</code>, <code>titulo</code>, <code>descripcion</code>, <code>autor</code>, <code>estado</code>, <code>urlMaquina</code>, <code>urlRemoto</code>, <code>imagen</code>", t_cell), Paragraph("Solo se muestran en <code>05</code> los que tienen <code>estado: \"publicado\"</code>.", t_cell)],
        [Paragraph("<b>multimedia[]</b>", t_cell_b), Paragraph("<code>id</code>, <code>tipo</code>, <code>titulo</code>, <code>fecha</code>, <code>autor</code>, <code>descripcion</code>, <code>url</code>, <code>estado</code>", t_cell), Paragraph("Tipos: <code>radio</code>, <code>postal</code>, <code>guia</code>, <code>explicador</code>. Entradas sin <code>url</code> en <code>borrador</code>.", t_cell)],
        [Paragraph("<b>entrega.json</b> (constructor)", t_cell_b), Paragraph("<code>seccion</code>, <code>titulo</code>, <code>fecha</code>, <code>precio</code>, <code>imagen</code>, <code>cuerpo</code>, <code>estado: \"borrador\"</code>", t_cell), Paragraph("Generado por el Antigravity del constructor en su repo aislado para integración directa por el Antigravity Maestro.", t_cell)],
    ]
    story.append(table_styled(schema, [115, 225, 175.27], c_blue))

    doc.build(story)
    print(f"PDF v2 generado: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
