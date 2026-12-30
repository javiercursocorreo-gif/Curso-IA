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
PDF_OUT = os.path.join(BASE_DIR, "07_ARQUITECTURA_DESARROLLO_Y_SEGURIDAD_WEB_MAYORES.pdf")
CONTENT_WIDTH = 515.27


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=36,
        bottomMargin=36,
        title="Arquitectura, Desarrollo y Seguridad v2: Web Centro de Mayores Santa Eugenia",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_rose = colors.HexColor('#BE123C')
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
                                fontSize=9.2, leading=12.6, textColor=c_slate, spaceAfter=4)
    t_head = ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold',
                            fontSize=8.5, leading=11.3, textColor=colors.white)
    t_cell = ParagraphStyle('TC', parent=styles['Normal'], fontName='Helvetica',
                            fontSize=8.3, leading=11.6, textColor=c_slate)
    t_cell_b = ParagraphStyle('TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
                              fontSize=8.3, leading=11.6, textColor=c_navy)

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
        b_style = ParagraphStyle('BT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=12.6, textColor=c_navy, spaceAfter=2.5)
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
            ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
            ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ]))
        return t

    story = []
    story.append(Paragraph("Arquitectura, Desarrollo y Seguridad · v2", title_style))
    story.append(Paragraph(
        "<b>Web del Centro de Mayores Santa Eugenia</b> · Modelo de repos aislados, Apps Script blindado y defensa anti-hacking (29/12/2026)",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_blue, spaceAfter=10))

    story.append(banner(
        "1. Arquitectura Real v2 (Repos Aislados · Cero Conflictos)",
        "Los alumnos y constructores nunca escriben en main de Curso-IA; solo el profesor + Antigravity Maestro integran y publican.",
        '#EFF6FF', '#1D4ED8'
    ))
    story.append(Spacer(1, 6))
    arch = [
        [Paragraph("Capa", t_head), Paragraph("Componente Real v2", t_head), Paragraph("Responsable y Permisos", t_head)],
        [Paragraph("<b>1. Entrada en aula</b>", t_cell_b), Paragraph("<code>15_FORMULARIO_ENTRADAS_WEB_MAYORES.html</code><br/>+ <code>15_APPS_SCRIPT_CODE.gs</code> (<code>doPost</code>)", t_cell), Paragraph("Alumnos (sin cuenta GitHub, solo código de clase <code>PIN_AULA</code> y casilla RGPD). Solo texto.", t_cell)],
        [Paragraph("<b>2. Buzón ordenado</b>", t_cell_b), Paragraph("Google Sheet (hoja <code>Entradas</code>)", t_cell), Paragraph("Propiedad del profesor. Compartido en modo <b>Lector</b> solo con los 2–3 constructores.", t_cell)],
        [Paragraph("<b>3. Repositorios aislados</b>", t_cell_b), Paragraph("GitHub personal de cada constructor<br/>(<code>GUIA_GITHUB_...html</code>)", t_cell), Paragraph("2–3 constructores suben ficha + imagen 16:9 + <code>entrega.json</code> solo a su propio repo. Aviso en Classroom (<code>890436514251</code>).", t_cell)],
        [Paragraph("<b>4. Integración y revisión</b>", t_cell_b), Paragraph("<code>Curso-IA</code> (<code>datos/web_data.json</code>)<br/>+ <code>05B_GESTOR_BACKEND_...html</code>", t_cell), Paragraph("Solo profesor + <b>Antigravity Maestro</b> recogen, auditan (Neon si es juego/HTML complejo), prueban en <code>05B</code> y publican en <code>main</code>.", t_cell)],
        [Paragraph("<b>5. Web pública +65</b>", t_cell_b), Paragraph("<code>05_WEB_PUBLICA_CENTRO_MAYORES.html</code>", t_cell), Paragraph("7 baldosas (incl. <b>Rincón de Juegos</b> y <b>Radio y Postales</b>). Sin Smart TV. Lee <code>web_data.json</code> con <code>cache: 'no-store'</code>.", t_cell)],
    ]
    story.append(table_styled(arch, [105, 195, 215.27], c_blue))
    story.append(Spacer(1, 9))

    story.append(banner(
        "2. Seguridad de la Capa de Envío (15 + Apps Script doPost)",
        "Blindajes reales aplicados en servidor tras la auditoría Red Team de Gemini 4 Neon.",
        '#ECFDF5', '#047857'
    ))
    story.append(Spacer(1, 6))
    gas = [
        [Paragraph("Control", t_head), Paragraph("Implementación en 15 / Code.gs", t_head), Paragraph("Qué Bloquea", t_head)],
        [Paragraph("<b>CORS sin preflight</b>", t_cell_b), Paragraph("<code>Content-Type: text/plain;charset=utf-8</code> (sin <code>no-cors</code>)", t_cell), Paragraph("Evita fallos CORS de <code>OPTIONS</code> y falsos <i>«¡Enviado!»</i>.", t_cell)],
        [Paragraph("<b>PIN sin default público</b>", t_cell_b), Paragraph("<code>PIN_AULA</code> en <code>ScriptProperties</code> (sin <code>'2026'</code> en código)", t_cell), Paragraph("Evita que cualquiera que lea el repo conozca el código de clase.", t_cell)],
        [Paragraph("<b>Límite pre-PIN</b>", t_cell_b), Paragraph("<code>CacheService</code>: <code>hits_</code> (100/h) y <code>badpin_</code> (20 fallos/h) <b>antes</b> de validar el PIN", t_cell), Paragraph("Corta ataques de fuerza bruta y spam antes de procesar.", t_cell)],
        [Paragraph("<b>Honeypot + tiempo</b>", t_cell_b), Paragraph("Campo oculto <code>website</code> + <code>elapsedMs &gt;= 3000</code> obligatorio", t_cell), Paragraph("Descarta bots automáticos incluso si omiten el campo.", t_cell)],
        [Paragraph("<b>Concurrencia</b>", t_cell_b), Paragraph("<code>LockService.getScriptLock().tryLock(10000)</code>", t_cell), Paragraph("Evita filas pisadas cuando pulsan varios alumnos a la vez.", t_cell)],
        [Paragraph("<b>Anti-Formula Injection</b>", t_cell_b), Paragraph("<code>sanitizeCell()</code> antepone <code>'</code> ante <code>= + - @ \\t \\r</code>", t_cell), Paragraph("Neutraliza fórmulas maliciosas al abrir el Google Sheet o exportar CSV.", t_cell)],
    ]
    story.append(table_styled(gas, [110, 215, 190.27], c_emerald))

    story.append(PageBreak())
    story.append(banner(
        "3. Seguridad Web, Same-Origin XSS y Fase Oficial Futura",
        "Defensas en 05, 05B, juegos HTML de alumnos y transición futura a servidores oficiales.",
        '#FFF1F2', '#BE123C'
    ))
    story.append(Spacer(1, 6))
    sec = [
        [Paragraph("Vector / Área", t_head), Paragraph("Defensa Obligatoria en v2", t_head)],
        [Paragraph("<b>Stored XSS / Inyección URL</b>", t_cell_b), Paragraph("<code>escapeHtml()</code> en todo <code>innerHTML</code>, <code>data-id</code> en lugar de IDs en <code>onclick</code> y validador <code>safeUrl()</code> (solo <code>http(s)://</code> o rutas relativas seguras) + <code>rel=\"noopener noreferrer\"</code>.", t_cell)],
        [Paragraph("<b>Same-Origin XSS (Juegos HTML)</b>", t_cell_b), Paragraph("Un juego <code>.html</code> subido al mismo dominio <code>github.io</code> comparte <code>localStorage</code> con el resto del curso. Por eso <b>ningún juego de alumno se sube sin auditoría previa</b> del Antigravity Maestro.", t_cell)],
        [Paragraph("<b>Discreción y cabeceras</b>", t_cell_b), Paragraph("<code>&lt;meta name=\"robots\" content=\"noindex, nofollow\"&gt;</code> en <code>05</code>, <code>05B</code> y <code>15</code>. En servidor oficial futuro añadir <code>X-Frame-Options: DENY</code> y <code>Content-Security-Policy: frame-ancestors 'none'</code>.", t_cell)],
        [Paragraph("<b>Validación de esquema</b>", t_cell_b), Paragraph("Lista blanca <code>ALLOWED_SECTIONS</code>, longitudes máximas y contrato <code>entrega.json</code> antes de integrar en <code>datos/web_data.json</code>.", t_cell)],
    ]
    story.append(table_styled(sec, [145, 370.27], c_rose))
    story.append(Spacer(1, 10))
    story.append(callout(
        "🔒 Nota Importante sobre Registro de Socios (Fase Futura vs. Prototipo Actual)",
        "Cualquier alta presencial de socios con <i>Nº de Socio + PIN</i> o base de datos SQL parametrizada aplica <b>únicamente en la fase futura bajo servidores oficiales</b> (Ayuntamiento/IAM o Comunidad/Madrid Digital-ICM). <b>Nunca</b> se implementa en el prototipo didáctico actual de GitHub Pages.",
        '#FFFBEB', '#D97706'
    ))
    story.append(Spacer(1, 8))
    story.append(callout(
        "🛠️ Demo Didáctica Asociada",
        "La simulación interactiva de 6 ataques reales (incl. XSS, Phishing, Fuerza bruta, JSON corrupto, Spam y Formula Injection en Google Sheets) y sus blindajes está en <code>11_DEMO_ATAQUE_Y_BLINDAJE_WEB_MAYORES.html</code>.",
        '#EFF6FF', '#1D4ED8'
    ))

    doc.build(story)
    print(f"PDF v2 generado: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
