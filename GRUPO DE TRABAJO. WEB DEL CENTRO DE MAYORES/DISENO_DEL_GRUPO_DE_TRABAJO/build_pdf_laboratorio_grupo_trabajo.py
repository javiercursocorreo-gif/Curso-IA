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
PDF_OUT = os.path.join(BASE_DIR, "PLAN_LABORATORIO_GRUPO_TRABAJO_WEB_CENTRO.pdf")


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
        title="Plan de Laboratorio: Grupo de Trabajo Avanzado - Web Centro de Mayores",
        author="Curso de IA"
    )

    styles = getSampleStyleSheet()
    c_navy = colors.HexColor('#0F172A')
    c_blue = colors.HexColor('#1D4ED8')
    c_emerald = colors.HexColor('#047857')
    c_amber = colors.HexColor('#B45309')
    c_slate = colors.HexColor('#334155')
    c_muted = colors.HexColor('#64748B')

    title_style = ParagraphStyle(
        'TitleMain', parent=styles['Title'], fontName='Helvetica-Bold',
        fontSize=17.5, leading=21, textColor=c_navy, spaceAfter=4, alignment=0
    )
    subtitle_style = ParagraphStyle(
        'SubMain', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.6, leading=13.5, textColor=c_muted, spaceAfter=8
    )
    h1_style = ParagraphStyle(
        'H1Custom', parent=styles['Heading1'], fontName='Helvetica-Bold',
        fontSize=12.5, leading=16, textColor=c_blue, spaceBefore=10, spaceAfter=4
    )
    h2_style = ParagraphStyle(
        'H2Custom', parent=styles['Heading2'], fontName='Helvetica-Bold',
        fontSize=10.5, leading=14, textColor=c_navy, spaceBefore=6, spaceAfter=3
    )
    body_style = ParagraphStyle(
        'BodyCustom', parent=styles['Normal'], fontName='Helvetica',
        fontSize=9.4, leading=13.5, textColor=c_slate, spaceAfter=5
    )
    bullet_style = ParagraphStyle(
        'BulletCustom', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=3.5
    )
    box_title_style = ParagraphStyle(
        'BoxTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=9.6, leading=13, textColor=c_navy, spaceAfter=3
    )
    t_head = ParagraphStyle(
        'TH', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.6, leading=11.5, textColor=colors.white
    )
    t_cell = ParagraphStyle(
        'TC', parent=styles['Normal'], fontName='Helvetica',
        fontSize=8.5, leading=11.8, textColor=c_slate
    )
    t_cell_b = ParagraphStyle(
        'TCB', parent=styles['Normal'], fontName='Helvetica-Bold',
        fontSize=8.5, leading=11.8, textColor=c_navy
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

    # CABECERA
    story.append(Paragraph("Plan del Laboratorio Avanzado: Web del Centro de Mayores", title_style))
    story.append(Paragraph(
        "<b>Documento de Relevo Post-Navidad (Sesión de Diseño del 03/12/2026)</b><br/>"
        "Acuerdos, auditoría crítica (<i>Roast Room</i>), arquitectura por carpetas sin conflictos en GitHub, "
        "comando de integración del profesor y hoja de ruta de las 3 sesiones piloto.",
        subtitle_style
    ))
    story.append(HRFlowable(width="100%", thickness=1.2, color=c_blue, spaceBefore=0, spaceAfter=8))

    # 1. CONTEXTO Y SEPARACIÓN DE CARPETAS
    story.append(Paragraph("1. Contexto, Origen y Separación de Carpetas", h1_style))
    story.append(Paragraph(
        "Tras presentar el <b>Monográfico 6 (Antigravity IDE y Gestión del Proyecto con IA)</b>, se prevé que al menos "
        "<b>3 o 4 alumnos sénior (+65)</b> especialmente motivados quieran ir más allá de las clases ordinarias y participar "
        "en un grupo avanzado fuera del horario lectivo, planteado como un <b>«Laboratorio de Prototipos»</b> (evitando el término "
        "académico «investigación» para no generar presión ni miedo al error).",
        body_style
    ))
    story.append(Paragraph(
        "Para proteger el trabajo real que ya está en marcha y poder retomarlo en enero sin mezclar archivos, la carpeta "
        "<code>GRUPO DE TRABAJO. WEB DEL CENTRO DE MAYORES/</code> queda dividida en dos espacios:",
        body_style
    ))
    story.append(Paragraph("• <b><code>DISENO_DEL_PROFESOR/</code>:</b> Contiene la web pública, el gestor backend, la pantalla de vestíbulo y los cuestionarios de requisitos ya desarrollados por el profesor (cuya depuración técnica del backend se completará durante las vacaciones de Navidad). Es el producto de referencia.", bullet_style))
    story.append(Paragraph("• <b><code>DISENO_DEL_GRUPO_DE_TRABAJO/</code>:</b> Espacio independiente del laboratorio piloto con los alumnos avanzados, sobre un repositorio de pruebas seguro en GitHub.", bullet_style))

    # 2. AUDITORÍA ROAST ROOM
    story.append(Paragraph("2. Conclusiones del Consejo Crítico (Roast Room · Modo B)", h1_style))
    story.append(Paragraph(
        "Sometida la iniciativa al debate de los <b>5 Arquetipos Universales + Presidente</b> (<i>Escéptico, Primeros Principios, "
        "Expansionista, Observador Externo y Ejecutor</i>), la propuesta obtuvo un <b>79 % OK</b> bajo formato de <b>Piloto Acotado</b> "
        "(frente al 35 % de un grupo abierto indefinido):",
        body_style
    ))
    story.append(Paragraph("• <b>Riesgo principal detectado:</b> La brecha entre ver al profesor manejar Antigravity en el aula y configurarlo en los portátiles de casa (cuentas Google/GitHub, permisos en Mac/Windows, cuotas). Sin límites claros, el profesor acabaría haciendo soporte técnico 1-a-1 por WhatsApp entre semana.", bullet_style))
    story.append(Paragraph("• <b>Regla anti-desgaste:</b> Cero soporte técnico 1-a-1 por WhatsApp entre sesiones. La instalación de <b>Antigravity IDE + Kit 02 + GitHub</b> se estabiliza y verifica en grupo durante la Sesión 1.", bullet_style))
    story.append(Paragraph("• <b>1 único proyecto común en el piloto:</b> En lugar de dar 4 proyectos distintos desde el día 1 (lo que fragmentaría al grupo en 4 tutorías paralelas), los 3–4 alumnos colaboran en <b>un mismo reto compartido</b> (una versión práctica de la web del Centro de Mayores).", bullet_style))
    story.append(Paragraph("• <b>Criterio de parada (<i>Kill Criteria</i>):</b> Si al terminar la 3.ª sesión más del 50 % del tiempo se ha ido en incidencias técnicas o quedan menos de 2 alumnos activos, se cierra el formato paralelo y se reconvierte en retos opcionales dentro de la clase normal.", bullet_style))

    # 3. EL PROBLEMA DE DIVIDIR UNA WEB Y LA SOLUCIÓN PROPUESTA
    story.append(Paragraph("3. Arquitectura Oficial: Por Carpetas Independientes + Punto de Control en GitHub", h1_style))
    story.append(Paragraph(
        "<b>El problema real de dividir código:</b> Un solo agente genera una web completa en ~10 minutos. Si 4 alumnos "
        "generan cada uno trozos de la misma web (tocando el mismo <code>index.html</code> o backend) en sus ordenadores locales "
        "y luego se intenta fusionar vía GitHub, el 80 % del tiempo se perderá en conflictos de <i>merge</i>, rutas rotas y diferencias de estilo.",
        body_style
    ))
    story.append(Spacer(1, 3))
    story.append(make_callout(
        "💡 SOLUCIÓN PROPUESTA: ARQUITECTURA MODULAR POR CARPETAS (CERO CONFLICTOS)",
        "1. <b>Esqueleto base único en GitHub:</b> El profesor publica una plantilla limpia con cabecera, hoja de estilos común y un índice capaz de cargar módulos independientes.<br/>"
        "2. <b>Propiedad exclusiva por carpeta:</b> Cada alumno trabaja en su ordenador con su Antigravity IDE <b>exclusivamente dentro de su carpeta asignada</b> (cero archivos compartidos, cero conflictos de Git).<br/>"
        "3. <b>Comando de Integración del Profesor (Punto de Control):</b> Cuando los alumnos suben su carpeta a GitHub, el profesor lanza a su Antigravity el comando/Skill de integración. El agente descarga todo, audita cada entrega, redacta el <i>feedback</i> por alumno y ensambla los módulos válidos en la web común.",
        bg_hex='#ECFDF5', border_hex='#059669'
    ))
    story.append(Spacer(1, 6))

    # Tabla de reparto modular ejemplo
    mod_data = [
        [Paragraph("Alumno / Rol", t_head), Paragraph("Carpeta Exclusiva en GitHub", t_head), Paragraph("Módulo Entregable (HTML/JSON autónomo)", t_head)],
        [Paragraph("<b>Profesor (Integrador)</b>", t_cell_b), Paragraph("<code>/</code> y <code>core/</code>", t_cell), Paragraph("Plantilla base común, estilos globales, validación automática y ensamblado final.", t_cell)],
        [Paragraph("<b>Alumno 1</b>", t_cell_b), Paragraph("<code>modulos/actividades/</code>", t_cell), Paragraph("Sección de Talleres y Actividades del Centro (horarios, fichas y filtro simple).", t_cell)],
        [Paragraph("<b>Alumno 2</b>", t_cell_b), Paragraph("<code>modulos/excursiones/</code>", t_cell), Paragraph("Sección de Viajes y Excursiones Culturales (tarjetas visuales y detalles).", t_cell)],
        [Paragraph("<b>Alumno 3</b>", t_cell_b), Paragraph("<code>modulos/tablon_avisos/</code>", t_cell), Paragraph("Tablón de Avisos y Novedades Urgentes (formato claro y legible para +65).", t_cell)],
        [Paragraph("<b>Alumno 4 (opcional)</b>", t_cell_b), Paragraph("<code>modulos/menu_comedor/</code>", t_cell), Paragraph("Menú Semanal del Comedor o Directorio de Servicios del Centro.", t_cell)],
    ]
    t_mod = Table(mod_data, colWidths=[110, 145, 260.27])
    t_mod.setStyle(TableStyle([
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
    story.append(t_mod)
    story.append(Spacer(1, 6))

    story.append(Paragraph("Cómo funciona el Ciclo de Integración y Feedback (Ida y Vuelta sin WhatsApp)", h2_style))
    story.append(Paragraph("1. <b>Entrega del alumno:</b> El alumno pide a su Antigravity local crear o mejorar su módulo dentro de su carpeta y subirlo a GitHub.", bullet_style))
    story.append(Paragraph("2. <b>Punto de Control del profesor:</b> El profesor pide a su Antigravity: <i>«Revisa e integra las entregas del laboratorio»</i>.", bullet_style))
    story.append(Paragraph("3. <b>Auditoría automática (Agent Evals + Verifica):</b> El agente hace <code>git pull</code>, comprueba cada carpeta (que no haya tocado archivos ajenos, enlaces rotos, sintaxis HTML/JS válida, contraste y legibilidad para +65) y genera un <b>informe de feedback claro por alumno</b> (qué está aprobado, qué falla y qué corregir).", bullet_style))
    story.append(Paragraph("4. <b>Corrección en casa:</b> El alumno recibe ese feedback (en un archivo <code>FEEDBACK_ENTREGAS.md</code> en el propio repo o en sesión), se lo pega a su Antigravity local para corregir su módulo y vuelve a subirlo.", bullet_style))

    story.append(PageBreak())

    # 4. HOJA DE RUTA DE LAS 3 SESIONES PILOTO
    story.append(Paragraph("4. Hoja de Ruta del Piloto (3 Sesiones de 1 Hora · Post-Navidad)", h1_style))
    ses_data = [
        [Paragraph("Sesión", t_head), Paragraph("Objetivo Principal", t_head), Paragraph("Actividades Concretas y Entregable", t_head)],
        [Paragraph("<b>Sesión 1</b><br/>Estabilización", t_cell_b), Paragraph("Dejar los PCs listos para trabajar sin soporte posterior.", t_cell), Paragraph("• Instalar/verificar <b>Antigravity IDE + Kit 02</b> (<code>AGENTS.md</code>, modo sin submits, <code>+ New Chat</code>).<br/>• Conectar cuenta <b>GitHub</b> y clonar el repo de pruebas del laboratorio.<br/>• Asignar a cada alumno su carpeta exclusiva en <code>modulos/</code> y hacer una primera subida de prueba («Hola mundo»).", t_cell)],
        [Paragraph("<b>Sesión 2</b><br/>Punto de Control", t_cell_b), Paragraph("Primer ciclo real de entrega, integración y feedback.", t_cell), Paragraph("• Revisar en directo las primeras versiones creadas en casa con su Antigravity.<br/>• Ejecutar el <b>Comando de Integración</b> del profesor en pantalla para que vean cómo la IA audita sus carpetas, detecta fallos y redacta el feedback.<br/>• Llevarse la lista de mejoras para iterar en casa.", t_cell)],
        [Paragraph("<b>Sesión 3</b><br/>Ensamblado Final", t_cell_b), Paragraph("Web común funcionando y valoración de continuidad.", t_cell), Paragraph("• Integrar las versiones corregidas de los 3–4 módulos en la web completa del laboratorio.<br/>• Probar el resultado final en navegador y móvil.<br/>• Decidir si se presenta 5 min en la clase general y si se abre un segundo ciclo temático.", t_cell)],
    ]
    t_ses = Table(ses_data, colWidths=[75, 140, 300.27])
    t_ses.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_blue),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_ses)
    story.append(Spacer(1, 8))

    # 5. FUTURAS LÍNEAS SI EL PILOTO TRIUNFA
    story.append(Paragraph("5. Siguientes Líneas de Trabajo (Ciclo 2 en Adelante)", h1_style))
    story.append(Paragraph(
        "Si las 3 sesiones piloto salen bien y el grupo quiere continuar, se abren estas 3 líneas para elegir:",
        body_style
    ))
    story.append(Paragraph("• <b>Su propio «Core» Personal:</b> Cada alumno monta en su PC su propio asistente con <code>AGENTS.md</code> y 2–3 Skills a medida para un proyecto personal (genealogía, viajes, biblioteca, música, gestión doméstica).", bullet_style))
    story.append(Paragraph("• <b>Co-creadores de Micro-Apps (<code>[NIV]</code>) y Simuladores:</b> Diseñar, probar y auditar nuevas herramientas prácticas o simuladores visuales para que luego los disfrute toda la clase general.", bullet_style))
    story.append(Paragraph("• <b>Radar de Mejora Continua, Vídeos de YouTube y Archivo Verificado:</b> Los propios alumnos pueden aportar vídeos de YouTube interesantes que hayan encontrado; el profesor y su asistente los auditan (<i>Modo Gobernanza</i> + <i>Video-to-Skill</i> + <i>Roast Room</i>) y, si aportan valor real, se incorporan al <b>Core Vivo</b> desplegándose automáticamente a todos los PCs. También se aplica <i>Deep Research</i> + <i>NotebookLM</i> + Skill <code>Verifica</code> sobre historia local, ciencia o cultura.", bullet_style))

    story.append(Spacer(1, 8))

    # 6. MECANISMO DE ACTUALIZACIÓN VIVA DEL CORE (3 CAPAS)
    story.append(Paragraph("6. Actualización Viva del Core del Alumno (Sistema en 3 Capas)", h1_style))
    story.append(Paragraph(
        "Dado que el Core (<code>AGENTS.md</code>, <code>GEMINI.md</code> y <code>.agents/skills/</code>) seguirá creciendo cada semana con "
        "nuevas mejoras, los alumnos no pueden quedarse congelados en la versión del primer día ni depender de reinstalar el Kit 02 entero "
        "(lo que pondría en riesgo sus propios proyectos). Se establece un sistema en <b>3 capas complementarias</b> apuntando siempre "
        "a una <b>URL fija de GitHub Pages</b> que publica solo los archivos del Core y un marcador <code>VERSION_CORE.txt</code>:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Capa 1 — Automática cada mañana / al arrancar (0 tokens):</b> Un mini-script ligero en código puro (siguiendo el patrón "
        "<i>Zero-Idle Dispatcher</i>, ejecutado al iniciar sesión o programado diariamente a primera hora para quienes no apagan el ordenador) "
        "compara <code>VERSION_CORE.txt</code> remoto frente al local. Si hay versión nueva, actualiza silenciosamente solo <code>AGENTS.md</code>, "
        "<code>GEMINI.md</code> y <code>.agents/skills/</code> sin tocar jamás las carpetas de trabajo del alumno.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>Capa 2 — Bajo demanda en el chat («Actualiza mi Core»):</b> El propio <code>AGENTS.md</code> del alumno incluye la orden natural "
        "<i>«Actualiza mi Core»</i> para que su agente compruebe y aplique la última versión en cualquier momento que el profesor avise de una mejora.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>Capa 3 — Enlace manual de respaldo en el Mapa:</b> En la tarjeta <code>02</code> de <code>MAPA_CLASE_7_GESTION.html</code> se mantiene "
        "un botón fijo de descarga del parche del Core (separado del Kit 02 completo) con la fecha y versión vigente visible.",
        bullet_style
    ))

    story.append(Spacer(1, 8))

    # 7. COMUNICACIÓN DEL GRUPO (CERO WHATSAPP)
    story.append(Paragraph("7. Comunicación del Grupo: Cero WhatsApp (Notificaciones Reales por Correo y Chat)", h1_style))
    story.append(Paragraph(
        "Se descarta usar WhatsApp personal (para no exponer el teléfono privado del profesor tras finalizar el proyecto) y también el tablón "
        "ordinario de Google Classroom (porque no garantiza notificaciones fiables por correo entre profesor y alumnos). En su lugar, se usan dos canales limpios y reversibles:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Google Chat (Espacio privado con correo docente aislado):</b> El profesor opera exclusivamente desde la cuenta docente <b><code>javie.curso.correo@gmail.com</code></b> (aislando por completo su correo personal y su teléfono privado). Se crea un Espacio en <code>chat.google.com</code> (integrado dentro del propio Gmail) invitando a los 3–4 miembros por su correo. Ofrece chat instantáneo y avisos reales en móvil/PC, y se cierra/elimina al terminar el piloto.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>GitHub Discussions / Issues (con <code>Watch ➔ All Activity</code>):</b> Cada participante activa una sola vez <i>Watch ➔ All Activity</i> en el repositorio del laboratorio para recibir correo automático ante cualquier hilo, entrega o actualización en <code>FEEDBACK_ENTREGAS.html</code>.",
        bullet_style
    ))

    story.append(Spacer(1, 8))

    # 8. BANCO DE IDEAS PARA EL SEGUNDO CICLO: APLICACIONES PARA MAYORES (+65)
    story.append(Paragraph("8. Banco de Ideas (Segundo Ciclo): Aplicaciones Útiles para Mayores (+65)", h1_style))
    story.append(Paragraph(
        "Una vez completado el piloto de la Web del Centro de Mayores, el grupo avanzado puede elegir nuevos retos en un segundo ciclo "
        "creando mini-aplicaciones reales pensadas por y para personas mayores:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Entrenamiento de Memoria y Agilidad Mental:</b> juegos de parejas con refranes o fotos históricas, listas de recados para recordar y cálculo suave con letra grande y voz.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>Bienestar y Día a Día:</b> recordatorio visual de citas/medicación, tabla guiada de estiramientos suaves o registro sencillo de paseos y tensión.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>Vida Social y Cultura del Centro:</b> recomendador de cine/libros entre socios, álbum de recuerdos musicales o mapa de excursiones accesibles.",
        bullet_style
    ))
    story.append(Paragraph(
        "• <b>Seguridad Digital Práctica:</b> asistente visual para detectar mensajes/SMS sospechosos y guía paso a paso para trámites cotidianos.",
        bullet_style
    ))
    story.append(Paragraph(
        "<i>Nota de viabilidad real: al ser aplicaciones web (HTML), <b>no necesitan Play Store ni App Store</b> (se abren con un enlace en el móvil o tablet). "
        "Las que no guardan datos personales (juegos de memoria, cálculo o guías) pueden usarse directamente en clase; las que manejen datos de socios o salud "
        "se plantean como <b>prototipos de demostración</b> para presentar a la Dirección del Centro.</i>",
        body_style
    ))
    story.append(Paragraph(
        "<i>Salvaguardia legal y de publicación: mientras el proyecto sea una práctica docente del taller, se aloja en la cuenta docente de GitHub "
        "(<code>javiercursocorreo-gif.github.io</code>, aislada del correo personal del profesor) y puede fijarse en el móvil con «Añadir a pantalla de inicio». "
        "Si la Dirección del Centro decidiera adoptarlo como servicio oficial para todos los socios, deberá alojarlo en su propio dominio/servidor institucional "
        "asumiendo su titularidad y cumplimiento RGPD.</i>",
        body_style
    ))

    story.append(Spacer(1, 8))

    # 9. CHECKLIST DE RETOMA EN ENERO
    story.append(make_callout(
        "🚀 9. CHECKLIST PARA RETOMAR EN ENERO (QUÉ PEDIRLE A ANTIGRAVITY)",
        "1. Confirmar que el backend y la web de referencia en <code>DISENO_DEL_PROFESOR/</code> han quedado depurados en Navidad.<br/>"
        "2. Subir la carpeta <code>infraestructura_repo_github/</code> a un nuevo repositorio público en GitHub (<code>laboratorio-web-centro-mayores</code>) y activar GitHub Pages + Discussions (<i>Watch ➔ All Activity</i>).<br/>"
        "3. Verificar que el <b>Core Vivo</b> (<code>MI_ESPACIO_ANTIGRAVITY.zip</code> + <code>core_vivo/</code>) está al día antes de la Sesión 1.<br/>"
        "4. Crear el Espacio de <b>Google Chat</b> por correo (cero WhatsApp) y convocar la Sesión 1 con el formato piloto de 3 sesiones.",
        bg_hex='#EFF6FF', border_hex='#1D4ED8'
    ))

    doc.build(story)
    print(f"PDF generado correctamente: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
