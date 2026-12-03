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
PDF_OUT = os.path.join(BASE_DIR, "DISENO_TECNICO_REPARTO_INTEGRACION_Y_FEEDBACK.pdf")


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Diseño Técnico: Reparto, Entrega, Integración y Feedback Automático",
        author="Curso de IA"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=16.5, leading=20, textColor=c_navy, spaceAfter=4, alignment=0
    )
    subtitle_style = ParagraphStyle(
        'SubMain', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.4, leading=13.2, textColor=c_muted, spaceAfter=8
    )
    h1_style = ParagraphStyle(
        'H1Custom', parent=styles['Heading1'], fontName='Helvetica-Bold',
        fontSize=12.2, leading=15.5, textColor=c_blue, spaceBefore=10, spaceAfter=4
    )
    h2_style = ParagraphStyle(
        'H2Custom', parent=styles['Heading2'], fontName='Helvetica-Bold',
        fontSize=10.2, leading=13.5, textColor=c_navy, spaceBefore=6, spaceAfter=3
    )
    body_style = ParagraphStyle(
        'BodyCustom', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.2, leading=13.2, textColor=c_slate, spaceAfter=4.5
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=3.2
    )
    box_title_style = ParagraphStyle(
        'BoxTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=9.4, leading=12.5, textColor=c_navy, spaceAfter=2.5
    )
    t_head = ParagraphStyle(
        'TH', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.4, leading=11, textColor=colors.white
    )
    t_cell = ParagraphStyle(
        'TC', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.3, leading=11.5, textColor=c_slate
    )
    t_cell_b = ParagraphStyle(
        'TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.3, leading=11.5, textColor=c_navy
    )

    def make_callout(title_text, body_html, bg_hex='#EFF6FF', border_hex='#2563EB'):
        content = [
            Paragraph(title_text, box_title_style),
            Paragraph(body_html, body_style)
        ]
        tbl = Table([[content]], colWidths=[515.27])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ('LINEBEFORE', (0, 0), (0, -1), 3.5, colors.HexColor(border_hex)),
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        return tbl

    story = []

    story.append(Paragraph("Diseño Técnico: Reparto, Entrega, Integración y Feedback Automático", title_style))
    story.append(Paragraph(
        "<b>Infraestructura Operativa del Laboratorio Avanzado (Web del Centro de Mayores)</b><br/>"
        "Especificación de carpetas aisladas en GitHub, reglas de entrega para alumnos sénior (+65), "
        "motor Python de pruebas automáticas (<i>Agent Evals</i>) e informe de feedback sin fricción.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.2, color=c_blue, spaceBefore=0, spaceAfter=8))

    # 1. REPARTO DE TRABAJO
    story.append(Paragraph("1. Mecanismo de Reparto de Trabajo (Aislamiento Total por Carpetas)", h1_style))
    story.append(Paragraph(
        "Para evitar conflictos de Git (<i>merge conflicts</i>) cuando 3 o 4 alumnos trabajan en paralelo desde sus casas, "
        "la arquitectura prohíbe editar archivos compartidos. El repositorio se divide en un <b>núcleo intocable</b> (gestionado "
        "por el profesor) y <b>carpetas modulares exclusivas</b> bajo <code>modulos/</code>:",
        body_style
    ))
    story.append(Paragraph("• <b>Núcleo del Profesor:</b> <code>index.html</code> (cargador dinámico), <code>modulos_aprobados.json</code>, <code>integrar_y_auditar.py</code> y <code>AGENTS.md</code>.", bullet_style))
    story.append(Paragraph("• <b>Carpetas de Alumnos:</b> <code>modulos/01_actividades/</code>, <code>modulos/02_excursiones/</code>, <code>modulos/03_tablon_avisos/</code>, <code>modulos/04_menu_comedor/</code>.", bullet_style))
    story.append(Paragraph("• <b>Contrato de cada módulo (2 archivos obligatorios):</b>", bullet_style))
    story.append(Paragraph("  1) <code>manifest.json</code>: metadatos del módulo (<code>id</code>, <code>titulo</code>, <code>autor</code>, <code>icono</code>, <code>descripcion</code>, <code>estado</code>).", bullet_style))
    story.append(Paragraph("  2) <code>modulo.html</code>: pieza HTML5 + CSS autocontenida (sin dependencias externas frágiles), renderizada de forma aislada dentro de la web principal.", bullet_style))

    # 2. FORMA DE ENTREGA
    story.append(Paragraph("2. Forma de Entrega de los Alumnos (Cero Comandos Complejos)", h1_style))
    story.append(Paragraph(
        "El alumno sénior (+65) no debe pelearse con ramas ni merges manuales. Dispone de dos vías equivalentes:",
        body_style
    ))
    story.append(Paragraph("• <b>Vía 1 — Lenguaje natural en Antigravity IDE (Principal):</b> El alumno dice <i>«Sube mi módulo al laboratorio»</i>. El archivo <code>AGENTS.md</code> del repositorio instruye al agente para validar que solo se haya modificado su carpeta asignada y ejecutar <code>entregar_modulo.py --modulo &lt;su_carpeta&gt;</code>.", bullet_style))
    story.append(Paragraph("• <b>Vía 2 — Script directo de entrega (<code>entregar_modulo.py</code>):</b> Verifica antes del <code>git push</code> que no existen cambios en <code>index.html</code> ni en carpetas de otros compañeros, evitando bloqueos accidentales.", bullet_style))
    story.append(Spacer(1, 4))
    story.append(make_callout(
        "🛡️ REGLA DE ORO ANTI-CONFLICTOS EN GITHUB",
        "Antes de cada entrega, <code>entregar_modulo.py</code> ejecuta <code>git pull --rebase origin main</code> y restringe el <code>git add</code> "
        "exclusivamente a <code>modulos/&lt;carpeta_del_alumno&gt;/</code>. Si dos alumnos suben a la vez desde casa, jamás se pisan entre sí.",
        bg_hex='#FEF3C7', border_hex='#D97706'
    ))

    # 3. INTEGRACIÓN Y PRUEBAS AUTOMÁTICAS
    story.append(Paragraph("3. Motor de Integración y Pruebas Automáticas (<code>integrar_y_auditar.py</code>)", h1_style))
    story.append(Paragraph(
        "Cuando el profesor ejecuta el <b>Comando de Integración</b> en su ordenador (o automáticamente en GitHub Actions mediante "
        "<code>.github/workflows/validar_entregas.yml</code>), el script <code>integrar_y_auditar.py</code> audita cada carpeta en <code>modulos/*/</code> "
        "mediante una batería de <b>Agent Evals deterministas</b>:",
        body_style
    ))

    eval_data = [
        [Paragraph("Prueba / Eval", t_head), Paragraph("Qué comprueba exactamente", t_head), Paragraph("Severidad si falla", t_head)],
        [Paragraph("<b>1. Estructura y Contrato</b>", t_cell_b), Paragraph("Existencia de <code>manifest.json</code> (JSON válido con campos obligatorios) y <code>modulo.html</code> no vacío.", t_cell), Paragraph("🔴 Bloqueante", t_cell)],
        [Paragraph("<b>2. HTML y Codificación</b>", t_cell_b), Paragraph("Presencia de etiqueta raíz HTML/contenido estructurado, <code>UTF-8</code> correcto y ausencia de etiquetas rotas sin cerrar básicas.", t_cell), Paragraph("🟡 Mejora / 🔴 Si vacío", t_cell)],
        [Paragraph("<b>3. Seguridad y Limpieza</b>", t_cell_b), Paragraph("Sin <code>alert()</code>/<code>confirm()</code> intrusivos, sin rutas locales privadas (<code>/Users/...</code> o <code>C:\\</code>) ni claves.", t_cell), Paragraph("🔴 Bloqueante", t_cell)],
        [Paragraph("<b>4. Contenido Real (+65)</b>", t_cell_b), Paragraph("Comprueba que el alumno ha sustituido la plantilla inicial (sin marcadores <code>PENDIENTE_ALUMNO</code>) y mantiene texto legible.", t_cell), Paragraph("🟡 Pendiente / Aviso", t_cell)],
        [Paragraph("<b>5. Aislamiento Git</b>", t_cell_b), Paragraph("Verifica que ningún alumno haya alterado <code>index.html</code> o carpetas ajenas.", t_cell), Paragraph("🔴 Bloqueante", t_cell)],
    ]
    t_eval = Table(eval_data, colWidths=[125, 290.27, 100])
    t_eval.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_navy),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_eval)
    story.append(Spacer(1, 6))

    story.append(PageBreak())

    # 4. FEEDBACK AUTOMÁTICO A LOS ALUMNOS
    story.append(Paragraph("4. Sistema de Feedback Automático e Integración en Vivo", h1_style))
    story.append(Paragraph(
        "Al finalizar la auditoría, <code>integrar_y_auditar.py</code> genera automáticamente tres salidas sincronizadas:",
        body_style
    ))
    story.append(Paragraph("1. <b><code>modulos_aprobados.json</code>:</b> Lista actualizada únicamente con los módulos que han superado las pruebas (🟢 Aprobado). La web principal <code>index.html</code> lee este JSON al instante en GitHub Pages.", bullet_style))
    story.append(Paragraph("2. <b><code>FEEDBACK_ENTREGAS.html</code>:</b> Tablero visual con semáforo (🟢 Integrado / 🟡 Con mejoras / 🔴 Error bloqueante) accesible en la propia web del laboratorio para que cada alumno vea su estado con claridad.", bullet_style))
    story.append(Paragraph("3. <b><code>FEEDBACK_ENTREGAS.md</code>:</b> Informe en texto limpio con un bloque <i>«Prompt listo para copiar en tu Antigravity»</i> por cada alumno que tenga avisos o fallos, para que pueda corregirlo en casa en un solo paso.", bullet_style))

    story.append(Spacer(1, 6))

    # 5. INVENTARIO DE INFRAESTRUCTURA CREADA
    story.append(Paragraph("5. Infraestructura Creada en <code>infraestructura_repo_github/</code>", h1_style))
    inv_data = [
        [Paragraph("Archivo / Carpeta", t_head), Paragraph("Función en el Repositorio del Laboratorio", t_head)],
        [Paragraph("<code>index.html</code>", t_cell_b), Paragraph("Web pública del Laboratorio (Centro de Mayores): carga dinámicamente los módulos de <code>modulos_aprobados.json</code> y enlaza al tablero de feedback.", t_cell)],
        [Paragraph("<code>integrar_y_auditar.py</code>", t_cell_b), Paragraph("Motor de pruebas (Agent Evals), integración en <code>modulos_aprobados.json</code> y generación de <code>FEEDBACK_ENTREGAS.md/.html</code>.", t_cell)],
        [Paragraph("<code>entregar_modulo.py</code>", t_cell_b), Paragraph("Script seguro de entrega para el alumno (valida aislamiento de carpeta y sube solo su módulo a GitHub).", t_cell)],
        [Paragraph("<code>AGENTS.md</code>", t_cell_b), Paragraph("Reglas de gobernanza dentro del repo del laboratorio para que el Antigravity de cada alumno trabaje sin romper nada.", t_cell)],
        [Paragraph("<code>modulos/01_...</code> a <code>04_...</code>", t_cell_b), Paragraph("4 carpetas plantilla listas con <code>manifest.json</code> y <code>modulo.html</code> base para repartir entre los alumnos.", t_cell)],
        [Paragraph("<code>.github/workflows/validar_entregas.yml</code>", t_cell_b), Paragraph("Workflow de GitHub Actions que ejecuta <code>integrar_y_auditar.py</code> automáticamente en cada push.", t_cell)],
    ]
    t_inv = Table(inv_data, colWidths=[175, 340.27])
    t_inv.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_blue),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_inv)
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "🚀 PUESTA EN MARCHA EN GITHUB (EN ENERO O CUANDO QUIERAS)",
        "1. Crea un repositorio nuevo en tu GitHub llamado <code>laboratorio-web-centro-mayores</code> (público para usar GitHub Pages gratis).<br/>"
        "2. Copia el contenido de <code>DISENO_DEL_GRUPO_DE_TRABAJO/infraestructura_repo_github/</code> dentro de ese repo y haz el primer <code>git push</code>.<br/>"
        "3. Activa <b>Settings ➔ Pages ➔ Branch: main</b>. Desde ese momento, cada entrega de los alumnos se audita, integra y genera su feedback automáticamente.",
        bg_hex='#ECFDF5', border_hex='#059669'
    ))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
