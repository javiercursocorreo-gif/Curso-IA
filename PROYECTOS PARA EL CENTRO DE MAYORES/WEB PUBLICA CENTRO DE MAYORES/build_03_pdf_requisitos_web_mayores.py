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
PDF_OUT = os.path.join(BASE_DIR, "03_ESPECIFICACION_REQUISITOS_WEB_CENTRO_MAYORES.pdf")
CONTENT_WIDTH = 515.27


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=36,
        bottomMargin=36,
        title="Especificación de Requisitos v2: Web Centro de Mayores Santa Eugenia",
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
                                fontSize=9.3, leading=12.8, textColor=c_slate, spaceAfter=4.5)
    t_head = ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold',
                            fontSize=8.6, leading=11.5, textColor=colors.white)
    t_cell = ParagraphStyle('TC', parent=styles['Normal'], fontName='Helvetica',
                            fontSize=8.4, leading=11.8, textColor=c_slate)
    t_cell_b = ParagraphStyle('TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
                              fontSize=8.4, leading=11.8, textColor=c_navy)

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

    def callout(title_txt, body_html, bg_hex='#F8FAFC', border_hex='#2563EB'):
        b_style = ParagraphStyle('BT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.6, leading=12.8, textColor=c_navy, spaceAfter=2.5)
        tbl = Table([[[Paragraph(title_txt, b_style), Paragraph(body_html, body_style)]]], colWidths=[CONTENT_WIDTH])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ('LINEBEFORE', (0, 0), (0, -1), 3.8, colors.HexColor(border_hex)),
            ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
            ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        return tbl

    def table_styled(data, widths, head_color):
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), head_color),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 5.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5.5),
            ('LEFTPADDING', (0, 0), (-1, -1), 6.5), ('RIGHTPADDING', (0, 0), (-1, -1), 6.5),
        ]))
        return t

    story = []
    story.append(Paragraph("Especificación de Requisitos · v2", title_style))
    story.append(Paragraph(
        "<b>Web del Centro de Mayores Santa Eugenia</b> · Arquitectura auditada (29/12/2026) · Sin Smart TV · Flujo HTML +65 → Apps Script → Google Sheet → Repos aislados → 05B",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_blue, spaceAfter=10))

    story.append(banner(
        "1. Alcance y Arquitectura Oficial v2",
        "Qué incluye el sistema y qué queda deliberadamente fuera para garantizar sencillez, seguridad y viabilidad real +65.",
        '#EFF6FF', '#1D4ED8'
    ))
    story.append(Spacer(1, 7))
    arch = [
        [Paragraph("Pieza", t_head), Paragraph("Archivo / Servicio", t_head), Paragraph("Función Principal", t_head)],
        [Paragraph("<b>Web Pública (Frontend)</b>", t_cell_b), Paragraph("<code>05_WEB_PUBLICA_CENTRO_MAYORES.html</code>", t_cell), Paragraph("Portal móvil-first para socios (7 baldosas, accesibilidad A−/A+ y Modo oscuro persistentes, lectura en voz alta es-ES).", t_cell)],
        [Paragraph("<b>Bandeja de Revisión (Backend)</b>", t_cell_b), Paragraph("<code>05B_GESTOR_BACKEND_CENTRO_MAYORES.html</code>", t_cell), Paragraph("Noticias (con varita mágica demo), Catálogo de Juegos, Radio/Postales y Estadísticas locales. Sin Smart TV.", t_cell)],
        [Paragraph("<b>Fuente Única de Datos</b>", t_cell_b), Paragraph("<code>datos/web_data.json</code>", t_cell), Paragraph("Catálogo publicado leído siempre con <code>cache: 'no-store'</code> para evitar caché zombi de <code>localStorage</code>.", t_cell)],
        [Paragraph("<b>Formulario de Entradas +65</b>", t_cell_b), Paragraph("<code>15_FORMULARIO_ENTRADAS_WEB_MAYORES.html</code><br/>+ <code>15_APPS_SCRIPT_CODE.gs</code>", t_cell), Paragraph("Recibe propuestas de <b>solo texto</b> en clase con PIN, casilla RGPD, honeypot y bloqueo de concurrencia hacia el Google Sheet del profesor.", t_cell)],
        [Paragraph("<b>Repos Aislados Constructores</b>", t_cell_b), Paragraph("GitHub personal de cada constructor<br/>(<code>GUIA_GITHUB_...html</code>)", t_cell), Paragraph("2–3 constructores leen el Sheet en modo <i>Lector</i>, generan ficha/foto/<code>entrega.json</code> y suben solo a su repo propio (nunca a <code>main</code> de <code>Curso-IA</code>).", t_cell)],
    ]
    story.append(table_styled(arch, [120, 175, 220.27], c_blue))
    story.append(Spacer(1, 8))
    story.append(callout(
        "🚫 Qué queda fuera de v2 (decisiones cerradas)",
        "1) <b>Smart TV del vestíbulo:</b> eliminada por completo (el centro ya gestiona su propio carrusel).<br/>"
        "2) <b>Imprimir folio en móvil:</b> ocultado en pantallas ≤ 768 px para evitar bloqueos con AirPrint/Android Print.<br/>"
        "3) <b>URLs y formularios complejos en 05B (Juegos/Multimedia):</b> sustituidos por vistas de solo catálogo con botones <i>Probar/Ver</i> y <i>Aprobar y Publicar</i>.",
        '#FFFBEB', '#D97706'
    ))

    story.append(PageBreak())
    story.append(banner(
        "2. Requisitos Funcionales (RF)",
        "Comportamiento obligatorio de Frontend, Formulario +65, Flujo de Constructores y Panel de Revisión 05B.",
        '#ECFDF5', '#047857'
    ))
    story.append(Spacer(1, 7))
    rfs = [
        [Paragraph("ID", t_head), Paragraph("Requisito Funcional", t_head), Paragraph("Criterio de Aceptación", t_head)],
        [Paragraph("<b>RF-01</b>", t_cell_b), Paragraph("Portada de 7 baldosas", t_cell), Paragraph("Excursiones, Talleres, Cafetería, Normas, Guías, Rincón de Juegos y Radio/Postales con fotos reales o Nano Banana 3.", t_cell)],
        [Paragraph("<b>RF-02</b>", t_cell_b), Paragraph("Menú Cafetería L–D automático", t_cell), Paragraph("Título con semana actual automática (ej. <i>semana 11 al 17 de Enero</i>), botón inferior para todo el mes por semanas y aviso de 14 alérgenos (UE 1169/2011).", t_cell)],
        [Paragraph("<b>RF-03</b>", t_cell_b), Paragraph("Lectura en voz alta +65", t_cell), Paragraph("Lee título + metadatos (fecha/hora/precio) + cuerpo con voz <code>es-ES</code>, velocidad <code>0.82</code>, pausas reales en punto y aparte, y horas sin <code>:</code> (ej. <i>8 y 30 horas</i>).", t_cell)],
        [Paragraph("<b>RF-04</b>", t_cell_b), Paragraph("Navegación atrás fiable", t_cell), Paragraph("Pila <code>{ viewId, itemKey }</code> + <code>history.pushState</code> / <code>popstate</code> para soportar botón/gesto atrás del móvil y volver de Menú Mensual a Menú Semanal.", t_cell)],
        [Paragraph("<b>RF-05</b>", t_cell_b), Paragraph("Accesibilidad persistente", t_cell), Paragraph("Botones <code>A− / A+</code> (16–28 px) y <code>Modo oscuro / Modo claro</code> guardados en <code>localStorage</code>; tarjetas con <code>role=\"button\"</code> y soporte teclado.", t_cell)],
        [Paragraph("<b>RF-06</b>", t_cell_b), Paragraph("Formulario HTML +65 blindado", t_cell), Paragraph("Envío solo texto por <code>text/plain</code> (sin <code>no-cors</code>) a Apps Script con <code>PIN_AULA</code>, casilla RGPD, <code>LockService</code>, <code>CacheService</code> (100/h) y anti-fórmulas.", t_cell)],
        [Paragraph("<b>RF-07</b>", t_cell_b), Paragraph("Integración aislada y 05B", t_cell), Paragraph("Solo el profesor + Antigravity Maestro integran entregas en <code>datos/web_data.json</code> como <code>borrador</code>. En <code>05B</code> se prueban y aprueban (aviso honesto de publicación local).", t_cell)],
        [Paragraph("<b>RF-08</b>", t_cell_b), Paragraph("Varita mágica en Noticias (05B)", t_cell), Paragraph("Botón <code>Pulir con IA (Gemini)</code> en modo demostración local de aula para formatear notas sueltas en tono cordial del Centro de Mayores Santa Eugenia.", t_cell)],
    ]
    story.append(table_styled(rfs, [46, 150, 319.27], c_emerald))

    story.append(Spacer(1, 10))
    story.append(banner(
        "3. Requisitos No Funcionales (RNF): Seguridad, Legal y RGPD",
        "Blindajes obligatorios derivados de la Auditoría Gemini 4 Neon y del Informe Legal 06.",
        '#F5F3FF', '#6D28D9'
    ))
    story.append(Spacer(1, 7))
    rnfs = [
        [Paragraph("ID", t_head), Paragraph("Ámbito", t_head), Paragraph("Exigencia Obligatoria", t_head)],
        [Paragraph("<b>RNF-01</b>", t_cell_b), Paragraph("Anti-XSS / URLs", t_cell), Paragraph("<code>escapeHtml()</code> en todo renderizado dinámico y <code>safeUrl()</code> permitiendo solo <code>http(s)://</code> o rutas relativas seguras (sin <code>javascript:</code> ni <code>data:</code>).", t_cell)],
        [Paragraph("<b>RNF-02</b>", t_cell_b), Paragraph("Discreción / Noindex", t_cell), Paragraph("<code>&lt;meta name=\"robots\" content=\"noindex, nofollow\"&gt;</code> en <code>05</code>, <code>05B</code> y <code>15</code>. Acceso por enlace o QR.", t_cell)],
        [Paragraph("<b>RNF-03</b>", t_cell_b), Paragraph("Identidad No Oficial", t_cell), Paragraph("Cabecera <i>Tablón Digital del Taller · Proyecto Educativo (No Oficial)</i> y pie con fecha real <code>updatedAt</code>, remitiendo a Secretaría.", t_cell)],
        [Paragraph("<b>RNF-04</b>", t_cell_b), Paragraph("Privacidad / RGPD", t_cell), Paragraph("Cero DNI, teléfonos privados, correos o fotos sin permiso. Google Sheet privado compartido en <i>Lector</i> solo con los 2–3 constructores.", t_cell)],
        [Paragraph("<b>RNF-05</b>", t_cell_b), Paragraph("Respaldo y Rollback", t_cell), Paragraph("Etiqueta Git <code>web-mayores-respaldo-20261229</code> y conservación de formularios previos <code>02</code> y plantilla Google Form <code>14</code>.", t_cell)],
    ]
    story.append(table_styled(rnfs, [50, 115, 350.27], c_purple))

    doc.build(story)
    print(f"PDF v2 generado: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
