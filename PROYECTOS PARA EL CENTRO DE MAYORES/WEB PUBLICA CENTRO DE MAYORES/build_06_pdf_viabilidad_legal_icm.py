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
PDF_OUT = os.path.join(BASE_DIR, "06_INFORME_LEGAL_Y_PROCEDIMIENTO_ICM_WEB_MAYORES.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Informe Legal y Procedimiento IAM: Web Pública del Centro de Mayores Santa Eugenia",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_red = colors.HexColor('#B91C1C')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=17.5, leading=21.5, textColor=c_navy, spaceAfter=5, alignment=0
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

    def make_section_banner(number_title, subtitle_text, bg_hex='#FEF2F2', border_hex='#B91C1C'):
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
    # PORTADA / RESUMEN EJECUTIVO PARA LA COORDINADORA
    # =========================================================================
    story.append(Paragraph("Informe Legal, Entrega a IAM y Mantenimiento de la Web", title_style))
    story.append(Paragraph(
        "<b>Documento Ejecutivo para la Coordinadora del Centro de Mayores Santa Eugenia (Ayuntamiento de Madrid)</b><br/>"
        "Análisis de consecuencias legales de publicar una web institucional, procedimiento oficial de traslado "
        "a <b>Informática del Ayuntamiento de Madrid (IAM)</b> y reparto del mantenimiento técnico.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_red, spaceBefore=0, spaceAfter=10))

    story.append(make_callout(
        "⚖️ Idea Clave para Dirección: Prototipo de Clase vs. Web Oficial en Producción",
        "El trabajo realizado en el taller de IA genera un <b>prototipo funcional completo</b> (Frontend y Panel de Gestión/Estadísticas). "
        "Sin embargo, una web pública oficial de un Centro Municipal de Mayores del <b>Ayuntamiento de Madrid</b> <b>no puede quedar alojada en servidores "
        "personales ni gratuitos</b> (como GitHub Pages o cuentas privadas). Para pasar a uso real con socios, debe entregarse a "
        "<b>Informática del Ayuntamiento de Madrid (IAM)</b> para que la auditen, la alojen en sus servidores oficiales "
        "y asuman su mantenimiento técnico.",
        bg_hex='#FEF2F2', border_hex='#B91C1C'
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Resumen de los 3 Pilares de este Informe", h2_style))
    story.append(Paragraph("1. <b>Consecuencias Legales y Riesgos:</b> Qué normativa aplica (LOPD/RGPD, Derecho a la Propia Imagen, Responsabilidad Civil, Alérgenos y Esquema Nacional de Seguridad) y cómo cumplirla sin riesgos.", bullet_style))
    story.append(Paragraph("2. <b>Procedimiento de Entrega a IAM (Ayuntamiento de Madrid):</b> Pasos formales para entregar el proyecto a los técnicos municipales y alojarlo en servidores oficiales.", bullet_style))
    story.append(Paragraph("3. <b>Modelo de Mantenimiento Futuro:</b> Separación clara entre el mantenimiento técnico (IAM) y la actualización diaria de contenidos (Centro / Secretaría bajo supervisión).", bullet_style))

    # =========================================================================
    # SECCIÓN 1: CONSECUENCIAS LEGALES PARA LA COORDINADORA
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. Consecuencias Legales de Publicar una Web Pública",
        "Aspectos jurídicos esenciales que debe conocer la Coordinadora antes de abrir la web al público.",
        bg_hex='#FEF2F2', border_hex='#B91C1C'
    ))
    story.append(Spacer(1, 8))

    leg_data = [
        [Paragraph("Área Legal / Norma", t_head), Paragraph("Riesgo si no se cumple", t_head), Paragraph("Medida Obligatoria en el Centro", t_head)],
        [
            Paragraph("<b>1. Protección de Datos</b><br/>RGPD / LOPDGDD (AEPD)", t_cell_b),
            Paragraph("Sanciones graves por exponer datos personales o de salud de personas mayores vulnerables.", t_cell),
            Paragraph("• Prohibido publicar listas de inscritos a excursiones, teléfonos o listados de asistencia.<br/>• Cualquier formulario debe pasar por el Delegado de Protección de Datos (DPD) de la CM.", t_cell)
        ],
        [
            Paragraph("<b>2. Derecho a la Propia Imagen</b><br/>LO 1/1982 y Art. 18.1 CE", t_cell_b),
            Paragraph("Demandas por publicar fotografías de socios en talleres o viajes sin permiso expreso.", t_cell),
            Paragraph("• Prohibido subir fotos de socios sin <b>autorización previa firmada por escrito</b>.<br/>• Usar imágenes genéricas o institucionales sin rostros identificables.", t_cell)
        ],
        [
            Paragraph("<b>3. Responsabilidad Civil y Avisos</b><br/>Veracidad Informativa", t_cell_b),
            Paragraph("Reclamaciones si un socio acude a un viaje o actividad con horario/precio desactualizado.", t_cell),
            Paragraph("• Incluir pie legal (<i>disclaimer</i>) indicando que la información oficial vinculante es la confirmada presencialmente en Secretaría / tablón.", t_cell)
        ],
        [
            Paragraph("<b>4. Seguridad Alimentaria</b><br/>Reglamento UE 1169/2011", t_cell_b),
            Paragraph("Infracción sanitaria si se publica el menú de cafetería sin advertir sobre alérgenos.", t_cell),
            Paragraph("• Indicar de forma visible los <b>14 alérgenos oficiales</b> o aviso expreso de consultar en barra antes de consumir.", t_cell)
        ],
        [
            Paragraph("<b>5. Esquema Nacional de Seguridad y Accesibilidad</b><br/>ENS (RD 311/2022) y RD 1112/2018", t_cell_b),
            Paragraph("Web institucional no autorizada en servidores externos o sin control de acceso al Backend.", t_cell),
            Paragraph("• Alojamiento exclusivo en servidores de <b>IAM</b>, acceso al Backend con usuario autenticado (Cl@ve / Corporativo) y diseño accesible WCAG 2.1 AA.", t_cell)
        ],
    ]
    story.append(styled_table(leg_data, [125, 160, 230.27], c_red))

    # =========================================================================
    # SECCIÓN 2: PROCEDIMIENTO DE ENTREGA A IAM (AYUNTAMIENTO DE MADRID)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. Procedimiento Oficial de Entrega a IAM (Ayuntamiento de Madrid)",
        "Cómo trasladar el proyecto desde el aula hasta los servidores corporativos de Informática del Ayuntamiento de Madrid.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Para que la web pase de ser un prototipo educativo a un servicio oficial del centro, debe seguirse el circuito técnico "
        "establecido con <b>Informática del Ayuntamiento de Madrid (IAM)</b>:",
        body_style
    ))

    icm_data = [
        [Paragraph("Paso", t_head), Paragraph("Responsable", t_head), Paragraph("Acción Concreta a Realizar", t_head)],
        [
            Paragraph("<b>Paso 1</b><br/>Validación Interna", t_cell_b),
            Paragraph("Coordinadora del Centro", t_cell),
            Paragraph("Revisar y aprobar la maqueta funcional (<code>05_WEB_PUBLICA_CENTRO_MAYORES.html</code>) y la especificación de requisitos junto al profesor.", t_cell)
        ],
        [
            Paragraph("<b>Paso 2</b><br/>Solicitud Formal a IAM", t_cell_b),
            Paragraph("Dirección del Centro", t_cell),
            Paragraph("Abrir petición oficial a <b>IAM (Ayuntamiento de Madrid)</b> adjuntando el paquete del prototipo (HTML/JS/CSS), los PDFs de requisitos y este informe.", t_cell)
        ],
        [
            Paragraph("<b>Paso 3</b><br/>Auditoría Técnica y ENS", t_cell_b),
            Paragraph("Técnicos de IAM", t_cell),
            Paragraph("IAM revisa el código, sustituye la memoria local de pruebas (<code>localStorage</code>) por base de datos corporativa, añade autenticación segura al Backend y valida accesibilidad y RGPD.", t_cell)
        ],
        [
            Paragraph("<b>Paso 4</b><br/>Alojamiento y Puesta en Marcha", t_cell_b),
            Paragraph("Técnicos de IAM", t_cell),
            Paragraph("Despliegue en los servidores oficiales del Ayuntamiento de Madrid (entorno de pruebas ➔ producción) con dominio institucional y certificado SSL.", t_cell)
        ],
    ]
    story.append(styled_table(icm_data, [75, 115, 325.27], c_blue))

    # =========================================================================
    # SECCIÓN 3: MANTENIMIENTO TÉCNICO Y DE CONTENIDOS
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "3. Modelo de Mantenimiento Futuro (Técnicos vs. Centro)",
        "Quién se encarga de cada tarea una vez la web está publicada en los servidores del Ayuntamiento de Madrid.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 8))

    mant_data = [
        [Paragraph("Tipo de Mantenimiento", t_head), Paragraph("Responsable", t_head), Paragraph("Tareas que Incluye", t_head)],
        [
            Paragraph("<b>Mantenimiento Técnico y Seguridad</b>", t_cell_b),
            Paragraph("<b>IAM (Ayuntamiento de Madrid)</b><br/>Técnicos informáticos municipales", t_cell),
            Paragraph(
                "• Operación de servidores 24/7 y monitorización.<br/>"
                "• Copias de seguridad automáticas (backups) y recuperación ante fallos.<br/>"
                "• Actualizaciones de seguridad, certificados SSL y cumplimiento ENS.<br/>"
                "• Gestión de altas/bajas de usuarios autorizados en el Backend.",
                t_cell
            )
        ],
        [
            Paragraph("<b>Mantenimiento de Contenidos</b>", t_cell_b),
            Paragraph("<b>Centro de Mayores</b><br/>(Coordinadora / Secretaría)", t_cell),
            Paragraph(
                "• Publicar y actualizar excursiones, talleres, menús de cafetería y avisos.<br/>"
                "• Subir locuciones y vídeos de ayuda (NotebookLM) revisados.<br/>"
                "• Aprobar borradores antes de su publicación visible al socio.<br/>"
                "• Verificar que no hay fotos sin permiso ni datos personales expuestos.",
                t_cell
            )
        ],
    ]
    story.append(styled_table(mant_data, [120, 130, 265.27], c_emerald))
    story.append(Spacer(1, 10))

    story.append(make_callout(
        "🛡️ Regla de Oro para Participación de los Alumnos en el Futuro",
        "Los alumnos del curso pueden colaborar redactando borradores o preparando propuestas en el entorno de prácticas, "
        "pero <b>nunca deben tener acceso directo de administrador al servidor oficial de IAM sin supervisión</b>. Toda "
        "publicación definitiva en la web oficial del centro debe ser aprobada previamente por la Coordinadora o Secretaría.",
        bg_hex='#ECFDF5', border_hex='#059669'
    ))

    # =========================================================================
    # SECCIÓN 4: ALTERNATIVAS DE ACCESO (INTRANET, KIOSCO Y WEB DISCRETA)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "4. Alternativas de Acceso: Intranet Local, Kiosco y Web Discreta",
        "Opciones técnicas reales para limitar la exposición en Internet mientras se decide el despliegue oficial en IAM.",
        bg_hex='#FFFBEB', border_hex='#D97706'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Dado que el prototipo combina archivos estáticos (<code>05</code>, <code>05B</code>, imágenes y <code>datos/web_data.json</code>) "
        "y un formulario interno de aula (<code>15_FORMULARIO_ENTRADAS_WEB_MAYORES.html</code> → <code>15_APPS_SCRIPT_CODE.gs</code> → Google Sheet) "
        "<b>que recoge únicamente propuestas de contenido público sin datos personales</b> (sin correo, sin IP, con PIN de aula y casilla RGPD), "
        "existen distintos niveles de exposición según el despliegue elegido para el <b>Centro de Mayores Santa Eugenia</b>:",
        body_style
    ))
    story.append(Spacer(1, 4))

    alt_data = [
        [Paragraph("Opción", t_head), Paragraph("Cómo funciona", t_head), Paragraph("Ventajas / Limitaciones", t_head)],
        [
            Paragraph("<b>A. Intranet pura</b><br/>(Solo Wi-Fi del centro)", t_cell_b),
            Paragraph("Un ordenador o Raspberry Pi conectado a la red local sirve la carpeta (<code>http://192.168.X.X:8000</code>). Los socios entran escaneando un QR en el tablón.", t_cell),
            Paragraph("<b>Ventaja:</b> 0 € y no sale a Internet.<br/><b>Limitación:</b> muchas redes municipales aplican <i>aislamiento Wi-Fi</i> (requiere permiso técnico) y <b>no se puede consultar desde casa</b> en el móvil.", t_cell)
        ],
        [
            Paragraph("<b>B. Modo Kiosco</b><br/>(Solo pantalla del hall)", t_cell_b),
            Paragraph("La web se abre en local desde una TV táctil, tablet o PC situado en la entrada del centro, sin necesidad de conexión externa.", t_cell),
            Paragraph("<b>Ventaja:</b> exposición nula a Internet y máxima fiabilidad.<br/><b>Limitación:</b> no permite consultarla desde el móvil ni desde casa.", t_cell)
        ],
        [
            Paragraph("<b>C. Web discreta</b><br/>(<i>noindex</i> + QR / clave opcional)", t_cell_b),
            Paragraph("Publicada en HTTPS normal añadiendo <code>&lt;meta name=\"robots\" content=\"noindex, nofollow\"&gt;</code> para que <b>no aparezca en buscadores</b> (Google/Bing). Opcionalmente se añade una clave sencilla de socio o acceso tipo Cloudflare Access.", t_cell),
            Paragraph("<b>Ventaja:</b> funciona 24 h <b>en el centro y desde casa</b> (enlace por WhatsApp/Classroom o QR).<br/><b>Nota:</b> <code>noindex</code> aporta discreción, no seguridad fuerte; para bloquear accesos externos se necesita clave o autenticación.", t_cell)
        ],
        [
            Paragraph("<b>D. Canal de WhatsApp</b><br/>(o Telegram Mini App)", t_cell_b),
            Paragraph("En <b>Canal de WhatsApp</b> (unidireccional) se fija el enlace de la web discreta y los socios entran con 1 toque sin ver teléfonos ajenos. En <b>Telegram</b> puede abrirse como Mini App sin salir del chat.", t_cell),
            Paragraph("<b>Ventaja:</b> los mayores ya usan WhatsApp a diario.<br/><b>Ojo RGPD:</b> evitar <i>grupos clásicos</i> gestionados con teléfonos de socios (exponen números). Usar siempre acceso <b>voluntario</b> (QR/enlace) y aviso no oficial.", t_cell)
        ],
    ]
    story.append(styled_table(alt_data, [110, 195, 210.27], c_blue))
    story.append(Spacer(1, 10))

    story.append(make_callout(
        "🌐 ¿Cómo funciona en el DNS si no está en Google?",
        "<b>DNS y Google son sistemas distintos.</b> El <b>DNS</b> es la guía telefónica de Internet: traduce el nombre de la web a la IP del servidor "
        "para que cualquier navegador la encuentre cuando ya conoce la dirección. <b>Google</b> es solo un escaparate de búsqueda. "
        "Con la etiqueta <code>noindex</code> la página sigue viva en el DNS y accesible 24 h desde casa mediante enlace directo o QR, "
        "pero pide a los buscadores que <b>no la muestren en sus resultados</b>.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "🏛️ Encaje Legal, RGPD, Accesibilidad y Administración Titular",
        "<b>1) Administración titular:</b> el Centro Municipal de Mayores Santa Eugenia depende del <b>Ayuntamiento de Madrid — Informática del Ayuntamiento de Madrid (IAM)</b>. El despliegue como «web oficial» requiere validación de IAM (ENS, accesibilidad RD 1112/2018 con Declaración de Accesibilidad y RGPD).<br/>"
        "<b>2) Uso actual como tablón didáctico del taller:</b> viable cumpliendo: (a) <b>cero datos personales de socios</b> (se autoriza el formulario de aula <code>15</code> solo para textos públicos, sin correo ni IP), (b) <b>aviso visible de proyecto educativo / no oficial</b> remitiendo a Secretaría, (c) <b>consentimiento Art. 4.1 y 6.1.a RGPD + LO 1/1982</b> revocable si aparecieran fotos identificables, (d) <b>alérgenos Reglamento UE 1169/2011 y RD 126/2015</b> verificables en cafetería, y (e) <b>sin cookies de rastreo</b> (el <code>localStorage</code> técnico para letra/modo oscuro está exento según la Guía AEPD).<br/>"
        "<b>3) Canal de WhatsApp:</b> siempre unidireccional, alta voluntaria mediante QR/enlace y descripción explícita de <i>«Canal no oficial del taller»</i> sin escudos institucionales ni datos personales.",
        bg_hex='#FFFBEB', border_hex='#D97706'
    ))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
