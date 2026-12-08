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
PDF_OUT = os.path.join(BASE_DIR, "07_ARQUITECTURA_DESARROLLO_Y_SEGURIDAD_WEB_MAYORES.pdf")

CONTENT_WIDTH = 515.27  # A4 (595.27 pt) - 2 * 40 pt margins


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Arquitectura de Desarrollo, Plan de Trabajo y Seguridad Anti-Hacking",
        author="Curso de Inteligencia Artificial (+65)"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_red = colors.HexColor('#B91C1C')
    c_amber = colors.HexColor('#B45309')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=17.2, leading=21, textColor=c_navy, spaceAfter=5, alignment=0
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
    # PORTADA: VISIÓN GENERAL DE ARQUITECTURA, PLAN DE TRABAJO Y SEGURIDAD
    # =========================================================================
    story.append(Paragraph("Arquitectura de Desarrollo, Plan de Trabajo y Seguridad", title_style))
    story.append(Paragraph(
        "<b>Manual Operativo para `PROYECTOS PARA EL CENTRO DE MAYORES`</b><br/>"
        "Cómo se crea el repositorio maestro en GitHub, cómo se reparte el trabajo por carpetas sin conflictos, "
        "cómo entregan y corrigen los alumnos, cómo se integra en la web final, cómo se comunican en el chat "
        "y qué <b>requisitos, diseño y pruebas anti-hacking</b> exige su publicación en Internet.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.4, color=c_blue, spaceBefore=0, spaceAfter=8))

    story.append(make_callout(
        "🧭 Principio Rector: Cero Conflictos en GitHub + Cero Soporte 1-a-1 por WhatsApp",
        "Si varios alumnos editan a la vez el mismo archivo (<code>index.html</code> o el Backend), aparecen conflictos "
        "de <i>merge</i> imposibles de resolver en clase. Por eso adoptamos una <b>arquitectura modular por carpetas "
        "exclusivas</b>: cada alumno o subequipo trabaja exclusivamente dentro de su carpeta, entrega con un solo "
        "comando y recibe el feedback automático del profesor en el propio repositorio.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Resumen del Ecosistema de Trabajo", h2_style))
    eco_data = [
        [Paragraph("Pilar", t_head), Paragraph("Solución Adoptada", t_head)],
        [Paragraph("<b>1. Repositorio Maestro</b>", t_cell_b), Paragraph("Un único repositorio GitHub (<code>proyectos-centro-mayores</code>) que aloja todos los proyectos del centro (Web Pública, Asistencia IA y futuros).", t_cell)],
        [Paragraph("<b>2. Reparto Modular</b>", t_cell_b), Paragraph("Cada módulo vive aislado en su carpeta (<code>modulos/01_...</code>) con propiedad exclusiva por alumno/equipo.", t_cell)],
        [Paragraph("<b>3. Entregas y Feedback</b>", t_cell_b), Paragraph("Subida con <code>entregar_modulo.py</code>; auditoría automática con <code>integrar_y_auditar.py</code> y retorno en <code>FEEDBACK_ENTREGAS.html</code>.", t_cell)],
        [Paragraph("<b>4. Web Final y Acceso</b>", t_cell_b), Paragraph("Ensamblado automático en <code>index.html</code> + <code>modulos_aprobados.json</code> y publicación inmediata en <b>GitHub Pages</b>.", t_cell)],
        [Paragraph("<b>5. Comunicación y Chat</b>", t_cell_b), Paragraph("Canal único ordenado (Google Classroom / foro de sesión + tablero de feedback); cero soporte técnico individual por WhatsApp.", t_cell)],
        [Paragraph("<b>6. Seguridad Anti-Hacking</b>", t_cell_b), Paragraph("Requisitos OWASP/ENS, diseño seguro sin secretos en cliente y checklist de pruebas antes de abrir a Internet o entregar a ICM.", t_cell)],
    ]
    story.append(styled_table(eco_data, [145, 370.27], c_navy))

    # =========================================================================
    # SECCIÓN 1: REPOSITORIO EN GITHUB Y REPARTO DE TRABAJO
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "1. Repositorio Único en GitHub y Reparto del Trabajo",
        "Estructura común para todos los proyectos del Centro de Mayores y aislamiento por carpetas para este proyecto.",
        bg_hex='#ECFDF5', border_hex='#047857'
    ))
    story.append(Spacer(1, 7))

    story.append(Paragraph("Cómo se crea el Repositorio Maestro en GitHub", h2_style))
    story.append(Paragraph("1. <b>Crear el repositorio:</b> En GitHub del profesor se crea un repositorio único llamado <code>proyectos-centro-mayores</code> (visibilidad pública para GitHub Pages de pruebas, o privada durante desarrollo interno).", bullet_style))
    story.append(Paragraph("2. <b>Estructura multi-proyecto:</b> Dentro de la raíz conviven carpetas independientes por cada proyecto del centro (ej. <code>web-publica-mayores/</code>, <code>asistencia-alumnos-ia/</code>), cada una con su propio portal y sus módulos.", bullet_style))
    story.append(Paragraph("3. <b>Activar GitHub Pages:</b> En <i>Settings ➔ Pages</i> se activa la rama <code>main</code> (carpeta raíz <code>/</code>) para obtener la URL pública de pruebas accesible desde cualquier móvil, tablet o PC del aula.", bullet_style))
    story.append(Spacer(1, 6))

    story.append(Paragraph("Reparto de Carpetas en `web-publica-mayores/` (Cero Conflictos)", h2_style))
    rep_data = [
        [Paragraph("Responsable", t_head), Paragraph("Carpeta Exclusiva", t_head), Paragraph("Qué Construye y Entrega", t_head)],
        [Paragraph("<b>Profesor (Integrador)</b>", t_cell_b), Paragraph("<code>/</code> y <code>core/</code>", t_cell), Paragraph("Esqueleto común (<code>index.html</code>), estilos base +65, scripts de auditoría y ensamblado final.", t_cell)],
        [Paragraph("<b>Equipo 1 (Frontend)</b>", t_cell_b), Paragraph("<code>modulos/01_actividades/</code>", t_cell), Paragraph("Clases y Talleres (horarios, aulas, filtros y fichas accesibles).", t_cell)],
        [Paragraph("<b>Equipo 2 (Frontend)</b>", t_cell_b), Paragraph("<code>modulos/02_excursiones/</code>", t_cell), Paragraph("Excursiones y Viajes (fechas, precios, plazas, inscripción).", t_cell)],
        [Paragraph("<b>Equipo 3 (Frontend)</b>", t_cell_b), Paragraph("<code>modulos/03_tablon_avisos/</code>", t_cell), Paragraph("Normas, Secretaría y Tablón de Avisos Urgentes.", t_cell)],
        [Paragraph("<b>Equipo 4 (Frontend)</b>", t_cell_b), Paragraph("<code>modulos/04_menu_comedor/</code>", t_cell), Paragraph("Cafetería, Menú del Día y aviso obligatorio de 14 alérgenos.", t_cell)],
        [Paragraph("<b>Equipo 5 (Plus NLM)</b>", t_cell_b), Paragraph("<code>modulos/05_guias_nlm/</code>", t_cell), Paragraph("Rincón de Ayuda con guías escritas + reproductor de Locuciones y Vídeos NotebookLM.", t_cell)],
        [Paragraph("<b>Equipo 6 (Backend/TV)</b>", t_cell_b), Paragraph("<code>modulos/06_backend_tv/</code>", t_cell), Paragraph("Gestor CMS con botón Gemini, Vista Previa, Editor TV 16:9 y Estadísticas.", t_cell)],
    ]
    story.append(styled_table(rep_data, [115, 145, 255.27], c_emerald))

    # =========================================================================
    # SECCIÓN 2: ENTREGAS, CORRECCIONES, INTEGRACIÓN Y ACCESO FINAL
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "2. Ciclo de Entregas, Correcciones, Integración y Acceso",
        "Flujo completo desde que el alumno programa en su PC hasta que toda la clase accede a la web integrada.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))
    story.append(Spacer(1, 7))

    ciclo_data = [
        [Paragraph("Paso", t_head), Paragraph("Quién actúa", t_head), Paragraph("Cómo funciona en la práctica", t_head)],
        [
            Paragraph("<b>1. Desarrollo Local</b>", t_cell_b),
            Paragraph("Alumno en su PC<br/>(Antigravity IDE)", t_cell),
            Paragraph("El alumno clona el repo, abre <b>solo su carpeta</b> en <code>modulos/</code> y pide a su Antigravity crear o mejorar su módulo siguiendo el Análisis Funcional (<code>04_ANALISIS_FUNCIONAL...pdf</code>).", t_cell)
        ],
        [
            Paragraph("<b>2. Subida de Entrega</b>", t_cell_b),
            Paragraph("Alumno", t_cell),
            Paragraph("Ejecuta <code>python3 entregar_modulo.py</code> (o pide a su Antigravity subir su carpeta). El script valida que <b>no haya tocado archivos ajenos</b>, hace <code>git add</code>, <code>commit</code> y <code>push</code> a GitHub.", t_cell)
        ],
        [
            Paragraph("<b>3. Auditoría y Feedback</b>", t_cell_b),
            Paragraph("Profesor<br/>(Punto de Control)", t_cell),
            Paragraph("El profesor ejecuta <code>integrar_y_auditar.py</code>. El motor hace <code>git pull</code>, verifica HTML/JS, contraste y accesibilidad +65, y genera <code>FEEDBACK_ENTREGAS.md</code> y <code>FEEDBACK_ENTREGAS.html</code>.", t_cell)
        ],
        [
            Paragraph("<b>4. Corrección</b>", t_cell_b),
            Paragraph("Alumno en casa", t_cell),
            Paragraph("El alumno abre <code>FEEDBACK_ENTREGAS.html</code>, lee su tarjeta (✅ Aprobado / ⚠️ A corregir), pega la corrección a su Antigravity local y vuelve a subir.", t_cell)
        ],
        [
            Paragraph("<b>5. Integración y Acceso</b>", t_cell_b),
            Paragraph("Web Final<br/>(GitHub Pages)", t_cell),
            Paragraph("Los módulos aprobados se registran en <code>modulos_aprobados.json</code>. El portal <code>index.html</code> los carga dinámicamente. Todos los alumnos acceden con la <b>URL única de GitHub Pages</b> desde móvil, tablet o PC.", t_cell)
        ],
    ]
    story.append(styled_table(ciclo_data, [105, 105, 305.27], c_blue))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Plan de Trabajo por Sesiones (Piloto + Reglas Anti-Desgaste)", h2_style))
    story.append(Paragraph("• <b>Sesión 1 (Estabilización en Aula):</b> Verificar Antigravity IDE + Kit + cuenta GitHub + clonado del repo y primera subida de prueba («Hola mundo») dentro de su carpeta asignada.", bullet_style))
    story.append(Paragraph("• <b>Sesión 2 (Primer Punto de Control):</b> Ejecutar en el proyector el script de auditoría para que vean cómo se revisan sus carpetas, se genera el feedback y se corrigen fallos.", bullet_style))
    story.append(Paragraph("• <b>Sesión 3 (Ensamblado Final y Fase 3 con Toda la Clase):</b> Integración en la web común, acceso de todos los alumnos en móvil/PC y carga de datos reales en grupos mixtos liderados por cada desarrollador.", bullet_style))
    story.append(Paragraph("• <b>Criterio de Parada (<i>Kill Criteria</i>):</b> Si tras 3 sesiones más del 50 % del tiempo se pierde en incidencias técnicas de PC o quedan menos de 2 alumnos activos, se cierra el desarrollo paralelo y se pasa a retos guiados en aula.", bullet_style))

    # =========================================================================
    # SECCIÓN 3: COMUNICACIÓN Y CHAT DEL EQUIPO
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "3. Protocolo de Comunicación y Chat del Grupo de Trabajo",
        "Canales oficiales para coordinarse sin saturar al profesor ni dispersar mensajes.",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))
    story.append(Spacer(1, 7))

    chat_data = [
        [Paragraph("Necesidad de Comunicación", t_head), Paragraph("Canal Oficial", t_head), Paragraph("Regla de Uso", t_head)],
        [
            Paragraph("<b>Avisos, enlaces y calendario de sesiones</b>", t_cell_b),
            Paragraph("<b>Google Classroom</b><br/>(Tablón del Grupo)", t_cell),
            Paragraph("El profesor publica allí la URL de GitHub Pages, fechas de entrega y enlace al repositorio.", t_cell)
        ],
        [
            Paragraph("<b>Correcciones técnicas de cada módulo</b>", t_cell_b),
            Paragraph("<b><code>FEEDBACK_ENTREGAS.html</code></b><br/>(Dentro del repo GitHub)", t_cell),
            Paragraph("Fuente única de verdad: cada alumno consulta ahí qué está aprobado y qué debe corregir, copiándolo directo a su Antigravity.", t_cell)
        ],
        [
            Paragraph("<b>Chat oficial y dudas del Grupo Constructor</b><br/>(cuando haya voluntarios)", t_cell_b),
            Paragraph("<b>GitHub Discussions</b><br/>(Pestaña Discussions del repo)", t_cell),
            Paragraph("Se activa en <i>Settings ➔ Features ➔ Discussions</i> y el profesor pulsa <i>Watch ➔ All Activity</i>. Manda <b>correo electrónico inmediato</b> cada vez que un alumno escribe (sin dar WhatsApp ni teléfono personal).", t_cell)
        ],
        [
            Paragraph("<b>Regla de soporte en aula</b>", t_cell_b),
            Paragraph("Primeros 15 min de sesión", t_cell),
            Paragraph("<b>Prohibido soporte técnico 1-a-1 por WhatsApp entre semana.</b> Las dudas de instalación o código se resuelven primero con su Antigravity local o en grupo en sesión.", t_cell)
        ],
    ]
    story.append(styled_table(chat_data, [145, 145, 225.27], c_amber))
    story.append(Spacer(1, 8))

    story.append(make_callout(
        "💬 Cómo plantear dudas sin bloquear al grupo",
        "Antes de escribir en el chat por un error en su PC, el alumno sigue la regla de los 2 pasos:<br/>"
        "1. Preguntar a su propio <b>Antigravity IDE</b> pegando el mensaje de error exacto.<br/>"
        "2. Si persiste, anotarlo para la sesión presencial (nunca enviar capturas por privado al profesor entre semana).",
        bg_hex='#FFFBEB', border_hex='#B45309'
    ))

    # =========================================================================
    # SECCIÓN 4: REQUISITOS, DISEÑO Y PRUEBAS ANTI-HACKING (INTERNET / ICM)
    # =========================================================================
    story.append(PageBreak())
    story.append(make_section_banner(
        "4. Seguridad Anti-Hacking (Si se Publica en Internet)",
        "Requisitos de ciberseguridad (OWASP / ENS), diseño seguro y batería de pruebas obligatorias antes de abrir a Internet.",
        bg_hex='#FEF2F2', border_hex='#B91C1C'
    ))
    story.append(Spacer(1, 7))

    story.append(Paragraph(
        "Mientras la web funciona como prototipo educativo estático (<code>localStorage</code> en aula), no existe base de datos real "
        "expuesta. Sin embargo, <b>si algún día se publica en Internet con Backend real</b> (bajo servidores de <b>ICM / Madrid Digital</b>), "
        "debe cumplir obligatoriamente estos tres niveles de defensa anti-hacking:",
        body_style
    ))

    sec_data = [
        [Paragraph("Nivel", t_head), Paragraph("Controles Técnicos Obligatorios (OWASP Top 10 / ENS)", t_head)],
        [
            Paragraph("<b>A. Requisitos de Seguridad</b>", t_cell_b),
            Paragraph(
                "• <b>HTTPS / TLS 1.3 obligatorio</b> en todo el dominio (HSTS activo, cero tráfico HTTP sin cifrar).<br/>"
                "• <b>Autenticación Fuerte en Backend:</b> Acceso de administradores y redactores mediante usuario corporativo + <b>Doble Factor (2FA / Cl@ve)</b> y roles mínimos (RBAC: Redactor solo crea borrador; Coordinadora aprueba).<br/>"
                "• <b>Cero Secretos en el Frontend:</b> Prohibido guardar contraseñas, tokens o API Keys de Gemini dentro del HTML/JavaScript visible en el navegador.<br/>"
                "• <b>Cabeceras HTTP de Protección:</b> <code>Content-Security-Policy (CSP)</code>, <code>X-Frame-Options: DENY</code> (anti-clickjacking) y <code>X-Content-Type-Options: nosniff</code>.",
                t_cell
            )
        ],
        [
            Paragraph("<b>B. Diseño Seguro (<i>Security by Design</i>)</b>", t_cell_b),
            Paragraph(
                "• <b>Anti-XSS (Cross-Site Scripting):</b> Nunca inyectar texto de formularios con <code>innerHTML</code> sin sanitizar; usar <code>textContent</code> o sanitización estricta en servidor.<br/>"
                "• <b>Anti-Inyección SQL / NoSQL:</b> Toda consulta en Backend debe usar <b>consultas parametrizadas</b> (prepared statements).<br/>"
                "• <b>Subida Segura de Archivos (Asistencia y NLM):</b> Validar tipo MIME real, extensión permitida (JPG/PNG, MP3/MP4), límite de tamaño y renombrado aleatorio fuera de rutas ejecutables.<br/>"
                "• <b>Protección Anti-Fuerza Bruta y DDoS:</b> <i>Rate limiting</i> en login y en endpoints de IA (análisis de fotos / Gemini) + copias de seguridad automáticas diarias aisladas.",
                t_cell
            )
        ],
        [
            Paragraph("<b>C. Pruebas de Seguridad Pre-Publicación</b>", t_cell_b),
            Paragraph(
                "1. <b>Prueba de Control de Acceso:</b> Intentar abrir URLs del Backend y APIs de publicación sin iniciar sesión o con usuario sin permisos (debe devolver <code>401/403</code>).<br/>"
                "2. <b>Prueba de Inyección y XSS:</b> Introducir etiquetas <code>&lt;script&gt;alert(1)&lt;/script&gt;</code> y comillas SQL en títulos/descripciones y verificar que se muestran como texto plano inocuo.<br/>"
                "3. <b>Escaneo de Secretos y Dependencias:</b> Auditar el repositorio Git buscando claves olvidadas y vulnerabilidades conocidas.<br/>"
                "4. <b>Auditoría Externa ICM:</b> Validación final de penetración y Esquema Nacional de Seguridad (ENS) por <b>Informática de la Comunidad de Madrid</b> antes del paso a producción.",
                t_cell
            )
        ],
        [
            Paragraph("<b>D. Registro Exclusivo de Socios (Sin Auto-Registro)</b>", t_cell_b),
            Paragraph(
                "• <b>Prohibido el auto-registro abierto:</b> No existe formulario público de «Crear cuenta» en Internet; así se impide que entren personas ajenas al centro y se evita que los mayores se bloqueen creando contraseñas.<br/>"
                "• <b>Alta presencial por Auxiliar de Secretaría:</b> El auxiliar comprueba presencialmente el <b>Carné de Socio / DNI</b> en el mostrador y da de alta al socio en la lista blanca autorizada.<br/>"
                "• <b>Acceso fácil y seguro para el mayor:</b> Secretaría le entrega un acceso personal validado (<b>código QR / enlace personal</b> o <b>Nº de Socio + PIN</b> con bloqueo automático tras 3 intentos fallidos) y puede revocar el acceso en 1 clic si causa baja.",
                t_cell
            )
        ],
    ]
    story.append(styled_table(sec_data, [120, 395.27], c_red))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
