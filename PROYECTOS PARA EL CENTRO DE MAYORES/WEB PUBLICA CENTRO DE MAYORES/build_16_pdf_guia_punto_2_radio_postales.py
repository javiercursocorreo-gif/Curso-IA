# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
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
GRAY_BG = colors.HexColor('#F8FAFC')
GRAY_BD = colors.HexColor('#CBD5E1')
TEXT = colors.HexColor('#1E293B')
MUTED = colors.HexColor('#475569')
RED_TX = colors.HexColor('#991B1B')
RED_BG = colors.HexColor('#FEF2F2')
RED_BD = colors.HexColor('#FCA5A5')


def st_box(text, style, bg, bd, pad=9, left_stripe=None):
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
        topMargin=32,
        bottomMargin=32,
        title="Guía Paso a Paso · Bienvenida al Centro · Santa Eugenia",
        author="Curso de Inteligencia Artificial (+65)"
    )

    s_sub = ParagraphStyle('sub', fontName='Helvetica', fontSize=9.2, leading=12.5, textColor=MUTED)
    s_h2 = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=NAVY, spaceBefore=7, spaceAfter=3)
    s_body = ParagraphStyle('body', fontName='Helvetica', fontSize=9.8, leading=13, textColor=TEXT, spaceAfter=3)
    s_step = ParagraphStyle('step', fontName='Helvetica', fontSize=9.6, leading=12.8, textColor=TEXT, leftIndent=12, spaceAfter=3)
    s_prompt = ParagraphStyle('prompt', fontName='Helvetica-Bold', fontSize=9.6, leading=12.8, textColor=NAVY)
    s_small = ParagraphStyle('small', fontName='Helvetica', fontSize=9.0, leading=12, textColor=TEXT)
    s_warn = ParagraphStyle('warn', fontName='Helvetica-Bold', fontSize=9.0, leading=12, textColor=RED_TX)

    story = []

    def page_header(num, badge, title, subtitle):
        story.append(st_box(
            f'<font size="8.2" color="#1D4ED8"><b>{badge}</b></font><br/>'
            f'<font size="13.5" color="#0F172A"><b>{num}. {title}</b></font><br/>'
            f'<font size="9.0" color="#475569">{subtitle}</font>',
            s_sub, BLUE_BG, BLUE_BD, pad=9, left_stripe=BLUE
        ))
        story.append(Spacer(1, 8))

    def entrega_box(filename_hint):
        story.append(Spacer(1, 7))
        story.append(st_box(
            '<b>DÓNDE Y CÓMO ENTREGARLO</b><br/>'
            '1. Ve a <b>Google Classroom</b> → tarea <b>«Entregas Web Centro de Mayores»</b>.<br/>'
            f'2. Pulsa <b>«Añadir o crear» → «Archivo»</b> y sube tu archivo (nombre sugerido: <b>{filename_hint}</b>).<br/>'
            '3. Pulsa <b>«Entregar»</b>. El profesor integrará la mejor versión en el botón <b>«Bienvenida al Centro»</b> de la portada.',
            s_small, GREEN_BG, GREEN_BD, pad=8, left_stripe=GREEN_BD
        ))

    # ==================== PÁGINA 1: BIENVENIDA EN AUDIO (NOTEBOOKLM) ====================
    page_header(
        '1',
        'BIENVENIDA AL CENTRO · GUÍA PASO A PASO EN CLASE',
        'Voz de Bienvenida al Centro (NotebookLM)',
        'Audio cercano de 2 minutos en formato charla de radio para saludar a quien entra por primera vez en la web.'
    )

    story.append(Paragraph('<b>Dirección web oficial:</b> <a href="https://notebooklm.google.com/" color="#1D4ED8">https://notebooklm.google.com/</a>', s_body))
    story.append(Paragraph('Pasos exactos (hazlos en este orden):', s_h2))
    for s in [
        '<b>Paso 1.</b> Entra en <b>notebooklm.google.com</b> y pulsa <b>«+ Crear»</b> (o «Nuevo cuaderno»).',
        '<b>Paso 2.</b> Pulsa <b>«Texto copiado»</b>.',
        '<b>Paso 3.</b> Copia el <b>TEXTO DE EJEMPLO</b> de abajo, pégalo y pulsa <b>«Insertar»</b>.',
        '<b>Paso 4.</b> A la derecha, en <b>Studio → Resumen de audio</b>, pulsa el <b>lápiz / «Personalizar»</b>, pega el <b>PROMPT</b> amarillo y pulsa <b>«Generar»</b>.',
        '<b>Paso 5.</b> Espera 1–2 minutos, escúchalo con <b>Play</b> y pulsa los <b>3 puntos → «Descargar»</b>.'
    ]:
        story.append(Paragraph(s, s_step))

    story.append(Paragraph('TEXTO DE EJEMPLO para pegar como fuente (copia todo el recuadro):', s_h2))
    story.append(st_box(
        '<b>Centro de Mayores Santa Eugenia (Madrid) — Bienvenida para nuevos socios y visitantes.</b><br/><br/>'
        '• <b>Quiénes somos:</b> un lugar acogedor de encuentro en el barrio para compartir tiempo, aprender cosas nuevas y disfrutar en compañía.<br/><br/>'
        '• <b>Qué puedes encontrar:</b> excursiones culturales por España, talleres de gimnasia, baile e informática, cafetería con menú casero y un ambiente muy cercano.<br/><br/>'
        '• <b>En nuestra web digital:</b> puedes consultar todo con letra grande, escuchar las fichas en voz alta, jugar en el Rincón de Juegos y ver la postal de bienvenida.<br/><br/>'
        '• <b>Cómo empezar:</b> acércate a secretaría o pregunta a cualquier compañero. ¡Las puertas están siempre abiertas!',
        ParagraphStyle('ex1', fontName='Helvetica', fontSize=9.6, leading=13.2, textColor=TEXT),
        GRAY_BG, GRAY_BD, pad=10
    ))

    story.append(Paragraph('PROMPT para pegar en «Resumen de audio → Personalizar»:', s_h2))
    story.append(st_box(
        'Haz una charla de bienvenida alegre, cercana y pausada en español para el botón de Bienvenida de la web del Centro de Mayores Santa Eugenia en Madrid, de unos 2 minutos. Dos locutores saludan con cariño a un socio nuevo, le cuentan el buen ambiente del centro, todo lo que puede disfrutar y le animan a participar sin miedo. Sin precios ni horarios largos, y sin palabras en inglés.',
        s_prompt, AMBER_BG, AMBER_BD, pad=9, left_stripe=AMBER_BD
    ))

    entrega_box('bienvenida_voz_TUNOMBRE.mp3')
    story.append(PageBreak())

    # ==================== PÁGINA 2: POSTAL ANIMADA DE BIENVENIDA (VÍDEO + MÚSICA) ====================
    page_header(
        '2',
        'BIENVENIDA AL CENTRO · GUÍA PASO A PASO EN CLASE',
        'Bienvenida al Centro: Postal animada (Vídeo + Música)',
        'Se compone de dos piezas que irán juntas en el botón de Bienvenida de la portada: 2A (Vídeo) + 2B (Música).'
    )

    # --- 2A. VÍDEO ---
    story.append(Paragraph('2A. Vídeo de la postal animada → Google Flow Vídeo', s_h2))
    story.append(Paragraph('<b>Web oficial:</b> <a href="https://labs.google/flow" color="#1D4ED8">https://labs.google/flow</a> · Pulsa <b>«+ New project»</b> (NO entres en «Flow TV»; máx. 3–4 clips/día).', s_body))
    for s in [
        '<b>Paso 1.</b> Entra en <b>labs.google/flow</b> y pulsa <b>«+ New project»</b>.',
        '<b>Paso 2.</b> NO arrastres imágenes. Pega el <b>PROMPT DE VÍDEO</b> y pulsa <b>generar</b>.',
        '<b>Paso 3.</b> Pulsa <b>«Download»</b> (se guarda el <b>.mp4</b> en Descargas).'
    ]:
        story.append(Paragraph(s, s_step))

    story.append(st_box(
        '<b>PROMPT DE VÍDEO (listo para copiar):</b><br/>'
        'Escena realista y luminosa en una plaza soleada de barrio en Madrid con árboles verdes, bancos de madera y personas mayores paseando tranquilamente. Luz cálida de mañana, ambiente sereno y acogedor, movimiento de cámara muy lento hacia delante (travelling suave), sin texto ni subtítulos, estilo cine documental.',
        s_prompt, AMBER_BG, AMBER_BD, pad=8, left_stripe=AMBER_BD
    ))
    story.append(Spacer(1, 5))
    story.append(st_box(
        '<b>Alternativa vídeo:</b> Escena realista y cálida en una cafetería luminosa con dos cafés con leche y churros sobre una mesa de madera junto a una ventana con sol de tarde, cámara muy lenta hacia la mesa, sin texto.',
        s_small, GRAY_BG, GRAY_BD, pad=7
    ))

    story.append(Spacer(1, 9))

    # --- 2B. MÚSICA ---
    story.append(Paragraph('2B. Música de la postal animada → Google AI Studio (Lyria 4)', s_h2))
    story.append(st_box(
        '<b>Ruta oficial:</b> NO se entra por labs.google/flow. Entra en <b>https://aistudio.google.com/</b> → menú izquierdo <b>«Audio»</b> → elige <b>«Lyria 4»</b>.',
        s_warn, RED_BG, RED_BD, pad=7, left_stripe=RED_TX
    ))
    story.append(Spacer(1, 4))
    for s in [
        '<b>Paso 1.</b> Entra en <a href="https://aistudio.google.com/" color="#1D4ED8"><b>aistudio.google.com</b></a> → menú izquierdo <b>«Audio»</b> → elige <b>«Lyria 4»</b>.',
        '<b>Paso 2.</b> NO subas ninguna imagen. Pega el <b>PROMPT DE MÚSICA</b> y pulsa <b>generar</b>.',
        '<b>Paso 3.</b> Escúchala con <b>Play</b> y pulsa <b>Descargar</b> (archivo de audio en Descargas).'
    ]:
        story.append(Paragraph(s, s_step))

    story.append(st_box(
        '<b>PROMPT DE MÚSICA (solo estilo, listo para copiar):</b><br/>'
        'Sintonía instrumental de 15 segundos exactos. Guitarra española alegre y acordeón suave, ritmo tranquilo, luminoso y acogedor, sin letra ni voz, volumen constante ideal como música de fondo, con final suave.',
        s_prompt, AMBER_BG, AMBER_BD, pad=8, left_stripe=AMBER_BD
    ))
    story.append(Spacer(1, 5))
    story.append(st_box(
        '<b>Alternativa música (piano y violín):</b> Sintonía instrumental de 15 segundos exactos. Piano cálido y violín suave de cafetería clásica, ritmo tranquilo, melodía serena y acogedora, sin letra ni voz, con final suave.',
        s_small, GRAY_BG, GRAY_BD, pad=7
    ))

    entrega_box('bienvenida_video_TUNOMBRE.mp4  y  bienvenida_musica_TUNOMBRE.mp3')

    doc.build(story)
    print(f"OK: {PDF_OUT}")


if __name__ == '__main__':
    build_pdf()
