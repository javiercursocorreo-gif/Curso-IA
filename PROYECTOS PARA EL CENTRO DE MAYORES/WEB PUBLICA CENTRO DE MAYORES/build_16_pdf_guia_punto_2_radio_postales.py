# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_OUT = os.path.join(BASE_DIR, "16_GUIA_PASO_A_PASO_RADIO_Y_POSTALES.pdf")
CONTENT_W = 515.27  # A4 (595.27) - 2 * 40 pt

NAVY = colors.HexColor('#0F172A')
BLUE = colors.HexColor('#1D4ED8')
BLUE_BG = colors.HexColor('#EFF6FF')
BLUE_BD = colors.HexColor('#93C5FD')
AMBER_BG = colors.HexColor('#FFFBEB')
AMBER_BD = colors.HexColor('#F59E0B')
GREEN_BG = colors.HexColor('#ECFDF5')
GREEN_BD = colors.HexColor('#10B981')
GREEN_TX = colors.HexColor('#065F46')
GRAY_BG = colors.HexColor('#F8FAFC')
GRAY_BD = colors.HexColor('#CBD5E1')
TEXT = colors.HexColor('#1E293B')
MUTED = colors.HexColor('#475569')
RED_TX = colors.HexColor('#991B1B')
RED_BG = colors.HexColor('#FEF2F2')
RED_BD = colors.HexColor('#FCA5A5')


def st_box(text, style, bg, bd, pad=10, left_stripe=None):
    t = Table([[Paragraph(text, style)]], colWidths=[CONTENT_W])
    cmds = [
        ('BACKGROUND', (0, 0), (-1, -1), bg),
        ('BOX', (0, 0), (-1, -1), 0.9, bd),
        ('LEFTPADDING', (0, 0), (-1, -1), pad + (4 if left_stripe else 0)),
        ('RIGHTPADDING', (0, 0), (-1, -1), pad),
        ('TOPPADDING', (0, 0), (-1, -1), pad - 1),
        ('BOTTOMPADDING', (0, 0), (-1, -1), pad - 1),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]
    if left_stripe:
        cmds.append(('LINEBEFORE', (0, 0), (0, -1), 4, left_stripe))
    t.setStyle(TableStyle(cmds))
    return t


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=36,
        bottomMargin=36,
        title="Guía Paso a Paso · Radio y Postales · Centro de Mayores Santa Eugenia",
        author="Curso de Inteligencia Artificial (+65)"
    )

    s_kicker = ParagraphStyle('kicker', fontName='Helvetica-Bold', fontSize=9.5, leading=12, textColor=BLUE)
    s_title = ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=14.5, leading=18, textColor=NAVY)
    s_sub = ParagraphStyle('sub', fontName='Helvetica', fontSize=9.5, leading=13, textColor=MUTED)
    s_h2 = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11.5, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=4)
    s_body = ParagraphStyle('body', fontName='Helvetica', fontSize=10, leading=13.5, textColor=TEXT, spaceAfter=4)
    s_step = ParagraphStyle('step', fontName='Helvetica', fontSize=10, leading=13.5, textColor=TEXT, leftIndent=14, spaceAfter=4)
    s_prompt = ParagraphStyle('prompt', fontName='Helvetica-Bold', fontSize=10, leading=13.5, textColor=NAVY)
    s_small = ParagraphStyle('small', fontName='Helvetica', fontSize=9.2, leading=12.5, textColor=TEXT)
    s_green = ParagraphStyle('green', fontName='Helvetica-Bold', fontSize=9.8, leading=13, textColor=GREEN_TX)
    s_warn = ParagraphStyle('warn', fontName='Helvetica-Bold', fontSize=9.5, leading=12.8, textColor=RED_TX)

    story = []

    def page_header(num, badge, title, subtitle):
        story.append(st_box(
            f'<font size="8.5" color="#1D4ED8"><b>{badge}</b></font><br/>'
            f'<font size="14" color="#0F172A"><b>{num}. {title}</b></font><br/>'
            f'<font size="9.2" color="#475569">{subtitle}</font>',
            s_sub, BLUE_BG, BLUE_BD, pad=10, left_stripe=BLUE
        ))
        story.append(Spacer(1, 10))

    def entrega_box(filename_hint):
        story.append(Spacer(1, 8))
        story.append(st_box(
            '<b>DÓNDE Y CÓMO ENTREGARLO (igual para las 3 piezas)</b><br/>'
            '1. Ve a <b>Google Classroom</b> → entra en la tarea <b>«Entregas Web Centro de Mayores»</b>.<br/>'
            f'2. Pulsa <b>«Añadir o crear» → «Archivo»</b> y sube el archivo descargado (nombre sugerido: <b>{filename_hint}</b>).<br/>'
            '3. Pulsa <b>«Entregar»</b> y listo. El profesor elegirá los mejores y los publicará en la Web del Centro.',
            s_small, GREEN_BG, GREEN_BD, pad=9, left_stripe=GREEN_BD
        ))

    # ==================== PÁGINA 1: NOTEBOOKLM ====================
    page_header(
        '1',
        'GUÍA PASO A PASO EN CLASE · WEB CENTRO DE MAYORES SANTA EUGENIA',
        'Bienvenida en audio al Centro (NotebookLM)',
        'Vas a crear una bienvenida cálida de radio (aprox. 2 minutos) para el botón «Bienvenida» de la portada.'
    )

    story.append(Paragraph('<b>Dirección web oficial:</b> <a href="https://notebooklm.google.com/" color="#1D4ED8">https://notebooklm.google.com/</a> (haz clic para abrirla en el navegador).', s_body))
    story.append(Spacer(1, 4))

    story.append(Paragraph('Pasos exactos (hazlos en este orden):', s_h2))
    steps_p1 = [
        '<b>Paso 1.</b> Entra en <b>notebooklm.google.com</b> con tu cuenta de Google y pulsa el botón <b>«+ Crear»</b> (o «Nuevo cuaderno»).',
        '<b>Paso 2.</b> Cuando te pregunte de dónde sacar la información, pulsa <b>«Texto copiado»</b>.',
        '<b>Paso 3.</b> Copia el <b>TEXTO DE EJEMPLO</b> del recuadro gris de abajo, pégalo dentro y pulsa <b>«Insertar»</b>. <i>(Si quieres, cambia el día o la excursión.)</i>',
        '<b>Paso 4.</b> Mira a la derecha, en el panel <b>«Studio»</b>. En <b>«Resumen de audio»</b> pulsa el botón de <b>lápiz / «Personalizar»</b>, pega el <b>PROMPT</b> del recuadro amarillo de abajo y pulsa <b>«Generar»</b>.',
        '<b>Paso 5.</b> Espera 1 o 2 minutos hasta que termine de crearse el audio. Pulsa <b>Play</b> para escucharlo. Si te gusta, pulsa los <b>3 puntos</b> del reproductor → <b>«Descargar»</b> (se guardará un archivo de audio en tu carpeta de Descargas).'
    ]
    for s in steps_p1:
        story.append(Paragraph(s, s_step))

    story.append(Paragraph('TEXTO DE EJEMPLO para pegar como fuente (copia todo el recuadro):', s_h2))
    story.append(st_box(
        '<b>Centro de Mayores Santa Eugenia (Madrid) — Bienvenida para nuevos socios y visitantes.</b><br/><br/>'
        '• <b>Quiénes somos:</b> un lugar acogedor de encuentro en el barrio para compartir tiempo, aprender cosas nuevas y disfrutar en compañía.<br/><br/>'
        '• <b>Qué puedes encontrar:</b> excursiones culturales por España, talleres de gimnasia, baile e informática, cafetería con menú casero y un ambiente muy cercano.<br/><br/>'
        '• <b>En nuestra web digital:</b> puedes consultar todo con letra grande, escuchar las fichas en voz alta, jugar en el Rincón de Juegos y ver las postales y sintonías creadas en el taller.<br/><br/>'
        '• <b>Cómo empezar:</b> acércate a secretaría o pregunta a cualquier compañero. ¡Las puertas están siempre abiertas!',
        ParagraphStyle('ex1', fontName='Helvetica', fontSize=9.6, leading=13.5, textColor=TEXT),
        GRAY_BG, GRAY_BD, pad=10
    ))

    story.append(Paragraph('PROMPT para pegar en «Resumen de audio → Personalizar»:', s_h2))
    story.append(st_box(
        'Haz una charla de bienvenida alegre, cercana y pausada en español para el botón de Bienvenida de la web del Centro de Mayores Santa Eugenia en Madrid, de unos 2 minutos. Imagina que dos locutores saludan con cariño a un socio nuevo, le cuentan el buen ambiente del centro, todo lo que puede disfrutar (excursiones, talleres, cafetería, juegos y postales) y le animan a participar sin miedo. Sin datos de precios ni horarios largos, y sin palabras en inglés.',,,
        s_prompt, AMBER_BG, AMBER_BD, pad=10, left_stripe=AMBER_BD
    ))

    story.append(Spacer(1, 6))
    story.append(Paragraph('<b>Si te atreves a cambiar algo (opcional):</b> añade una anécdota cariñosa del centro o el nombre de tu taller favorito en el recuadro de ejemplo.', s_sub))

    entrega_box('bienvenida_centro_TUNOMBRE.mp3')
    story.append(PageBreak())

    # ==================== PÁGINA 2: GOOGLE AI STUDIO (LYRIA 4 / FLOW MUSIC) ====================
    page_header(
        '2',
        'GUÍA PASO A PASO EN CLASE · WEB CENTRO DE MAYORES SANTA EUGENIA',
        'Sintonía musical del Centro (Google AI Studio · Lyria 4)',
        'Vas a crear una sintonía instrumental alegre de 15 segundos exactos para acompañar la Radio del Centro.'
    )

    story.append(Paragraph('<b>Dirección web oficial:</b> <a href="https://aistudio.google.com/" color="#1D4ED8">https://aistudio.google.com/</a> (<b>Google AI Studio</b> — NO se entra por <i>labs.google/flow</i>).', s_body))
    story.append(Spacer(1, 4))

    story.append(Paragraph('Pasos exactos (hazlos en este orden):', s_h2))
    steps_p2 = [
        '<b>Paso 1.</b> Entra en <b>aistudio.google.com</b> con tu cuenta de Google.',
        '<b>Paso 2.</b> En el <b>menú de la izquierda</b>, pulsa en <b>«Audio»</b>.',
        '<b>Paso 3.</b> Dentro de Audio, elige el modelo <b>«Lyria 4»</b>.',
        '<b>Paso 4.</b> <b>NO subas ninguna imagen.</b> Copia y pega el <b>PROMPT PRINCIPAL</b> del recuadro amarillo de abajo y pulsa el botón de <b>generar</b>.',
        '<b>Paso 5.</b> Cuando termine, pulsa <b>Play</b> para escucharla. Si te gusta, pulsa <b>Descargar</b> (se guardará el archivo de audio en tu carpeta de Descargas).'
    ]
    for s in steps_p2:
        story.append(Paragraph(s, s_step))

    story.append(Spacer(1, 4))
    story.append(Paragraph('PROMPT PRINCIPAL listo para copiar y pegar (opción recomendada):', s_h2))
    story.append(st_box(
        'Sintonía instrumental de 15 segundos exactos para la radio del Centro de Mayores Santa Eugenia en Madrid. Estilo guitarra española alegre y acordeón suave, ritmo tranquilo, luminoso y acogedor, sin letra ni voz, volumen constante ideal como música de fondo, con final suave.',
        s_prompt, AMBER_BG, AMBER_BD, pad=10, left_stripe=AMBER_BD
    ))

    story.append(Spacer(1, 8))
    story.append(Paragraph('Otras 2 ideas listas para copiar (solo si prefieres otro estilo):', s_h2))
    story.append(st_box(
        '<b>Opción B · Elegante de tarde (piano y violín):</b><br/>'
        'Sintonía instrumental de 15 segundos exactos para la radio de un centro de mayores en Madrid. Estilo piano cálido y violín suave de cafetería clásica, tranquila, serena y sin letra, con final suave.',
        s_small, GRAY_BG, GRAY_BD, pad=9
    ))
    story.append(Spacer(1, 6))
    story.append(st_box(
        '<b>Opción C · Castiza madrileña suave (organillo instrumental):</b><br/>'
        'Sintonía instrumental de 15 segundos exactos con aire castizo madrileño alegre y muy suave (chotis ligero instrumental de organillo sin estridencias), ideal para un saludo matinal de radio, sin letra ni voz.',
        s_small, GRAY_BG, GRAY_BD, pad=9
    ))

    story.append(Spacer(1, 8))
    story.append(st_box(
        '<b>Recuerda:</b> pide siempre <b>15 segundos exactos</b> y <b>sin letra ni voz</b>. Así sirve de sintonía de entrada o de música de fondo bajo el boletín de la Radio.',
        s_warn, RED_BG, RED_BD, pad=8, left_stripe=RED_TX
    ))

    entrega_box('sintonia_TUNOMBRE.mp3')
    story.append(PageBreak())

    # ==================== PÁGINA 3: GOOGLE FLOW VÍDEO ====================
    page_header(
        '3',
        'GUÍA PASO A PASO EN CLASE · WEB CENTRO DE MAYORES SANTA EUGENIA',
        'Postal animada de bienvenida (Google Flow Vídeo)',
        'Vas a crear un clip corto de vídeo (aprox. 8 segundos) para saludar desde la portada o compartir en WhatsApp.'
    )

    story.append(Paragraph('<b>Dirección web oficial:</b> <a href="https://labs.google/flow" color="#1D4ED8">https://labs.google/flow</a> (haz clic para abrirla en el navegador).', s_body))
    story.append(Spacer(1, 4))

    story.append(st_box(
        '<b>IMPORTANTE:</b> NO entres en «Flow TV». Pulsa siempre el botón <b>«+ New project»</b>. Cada cuenta gratuita tiene un máximo de <b>3 o 4 clips al día</b> (12 créditos por clip).',
        s_warn, RED_BG, RED_BD, pad=8, left_stripe=RED_TX
    ))
    story.append(Spacer(1, 6))

    story.append(Paragraph('Pasos exactos (hazlos en este orden):', s_h2))
    steps_p3 = [
        '<b>Paso 1.</b> Entra en <b>labs.google/flow</b> con tu cuenta de Google.',
        '<b>Paso 2.</b> Pulsa el botón <b>«+ New project»</b> para abrir un proyecto nuevo.',
        '<b>Paso 3.</b> <b>NO arrastres ni subas ninguna foto.</b> Copia y pega el <b>PROMPT PRINCIPAL</b> del recuadro amarillo de abajo (ya lleva la escena y el movimiento de cámara juntos) y pulsa <b>generar</b>.',
        '<b>Paso 4.</b> Espera a que aparezca el vídeo, míralo con <b>Play</b> y pulsa <b>«Download» / «Descargar»</b> (archivo <b>.mp4</b> en tu carpeta de Descargas).'
    ]
    for s in steps_p3:
        story.append(Paragraph(s, s_step))

    story.append(Paragraph('PROMPT PRINCIPAL listo para copiar y pegar (opción recomendada):', s_h2))
    story.append(st_box(
        'Escena realista y luminosa en una plaza soleada de barrio en Madrid con árboles verdes, bancos de madera y personas mayores paseando tranquilamente. Luz cálida de mañana, ambiente sereno y acogedor, movimiento de cámara muy lento hacia delante (travelling suave), sin texto ni subtítulos, estilo cine documental.',
        s_prompt, AMBER_BG, AMBER_BD, pad=10, left_stripe=AMBER_BD
    ))

    story.append(Spacer(1, 8))
    story.append(Paragraph('Otras 2 ideas listas para copiar (solo si prefieres otra escena):', s_h2))
    story.append(st_box(
        '<b>Opción B · Excursión de primavera:</b><br/>'
        'Escena realista y luminosa de un autobús turístico llegando tranquilamente a una plaza histórica de Segovia en una mañana soleada de primavera, luz dorada, movimiento de cámara muy lento y estable, sin texto ni subtítulos.',
        s_small, GRAY_BG, GRAY_BD, pad=9
    ))
    story.append(Spacer(1, 6))
    story.append(st_box(
        '<b>Opción C · Tarde de café y charla:</b><br/>'
        'Escena realista y cálida en una cafetería luminosa con dos cafés con leche y churros sobre una mesa de madera junto a una ventana con sol de tarde, ambiente hogareño, movimiento de cámara muy lento hacia la mesa, sin texto ni subtítulos.',
        s_small, GRAY_BG, GRAY_BD, pad=9
    ))

    entrega_box('postal_video_TUNOMBRE.mp4')

    doc.build(story)
    print(f"OK: {PDF_OUT}")


if __name__ == '__main__':
    build_pdf()
