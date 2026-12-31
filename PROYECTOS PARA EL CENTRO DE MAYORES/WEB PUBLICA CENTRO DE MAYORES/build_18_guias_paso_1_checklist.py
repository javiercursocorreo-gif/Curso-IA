# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTENT_W = 515.27

NAVY = colors.HexColor('#0F172A')
BLUE = colors.HexColor('#1D4ED8')
BLUE_BG = colors.HexColor('#EFF6FF')
BLUE_BD = colors.HexColor('#93C5FD')
AMBER = colors.HexColor('#B45309')
AMBER_BG = colors.HexColor('#FFFBEB')
AMBER_BD = colors.HexColor('#F59E0B')
GREEN = colors.HexColor('#15803D')
GREEN_BG = colors.HexColor('#ECFDF5')
GREEN_BD = colors.HexColor('#10B981')
PURPLE = colors.HexColor('#6D28D9')
PURPLE_BG = colors.HexColor('#F5F3FF')
PURPLE_BD = colors.HexColor('#C4B5FD')
GRAY_BG = colors.HexColor('#F8FAFC')
GRAY_BD = colors.HexColor('#CBD5E1')
TEXT = colors.HexColor('#1E293B')
MUTED = colors.HexColor('#475569')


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


def styles():
    return {
        'kicker': ParagraphStyle('kicker', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=BLUE),
        'title': ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=18, leading=22, textColor=NAVY),
        'sub': ParagraphStyle('sub', fontName='Helvetica', fontSize=10, leading=13.5, textColor=MUTED),
        'h2': ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=12.5, leading=16, textColor=NAVY),
        'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10.3, leading=14.5, textColor=TEXT),
        'prompt': ParagraphStyle('prompt', fontName='Helvetica', fontSize=9.8, leading=14, textColor=NAVY),
        'foot': ParagraphStyle('foot', fontName='Helvetica', fontSize=8.5, leading=11.5, textColor=MUTED),
    }


def build_one(filename, doc_title, kicker, heading, subtitle, accent, accent_bg, accent_bd, steps, prompt_title, prompt_text, tip_text, file_out_name):
    out = os.path.join(BASE_DIR, filename)
    s = styles()
    doc = SimpleDocTemplate(
        out,
        pagesize=A4,
        rightMargin=40, leftMargin=40, topMargin=34, bottomMargin=30,
        title=doc_title, author="Curso IA (+65) · Centro de Mayores Santa Eugenia"
    )
    story = []
    story.append(Paragraph(f"<font color='{accent.hexval()}'>{kicker}</font>", s['kicker']))
    story.append(Spacer(1, 4))
    story.append(Paragraph(heading, s['title']))
    story.append(Spacer(1, 4))
    story.append(Paragraph(subtitle, s['sub']))
    story.append(Spacer(1, 12))

    story.append(st_box(
        f"<b>Qué vas a conseguir hoy:</b> {file_out_name}",
        s['body'], GREEN_BG, GREEN_BD, pad=9, left_stripe=GREEN
    ))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Pasos exactos (en orden)", s['h2']))
    story.append(Spacer(1, 6))
    for i, step in enumerate(steps, 1):
        story.append(st_box(f"<b>{i}.</b> {step}", s['body'], GRAY_BG, GRAY_BD, pad=8, left_stripe=accent))
        story.append(Spacer(1, 6))

    story.append(Spacer(1, 6))
    story.append(Paragraph(prompt_title, s['h2']))
    story.append(Spacer(1, 6))
    story.append(st_box(prompt_text, s['prompt'], accent_bg, accent_bd, pad=10, left_stripe=accent))
    story.append(Spacer(1, 12))

    story.append(st_box(f"<b>Consejo rápido:</b> {tip_text}", s['body'], AMBER_BG, AMBER_BD, pad=9, left_stripe=AMBER))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "Curso de Inteligencia Artificial (+65) · Web Pública del Centro de Mayores Santa Eugenia · Guía individual (1 página)",
        s['foot']
    ))
    doc.build(story)
    assert os.path.getsize(out) > 1000, f"PDF vacio: {out}"
    print(f"OK: {filename} ({os.path.getsize(out)} bytes)")


def main():
    build_one(
        "18A_GUIA_1_1_AUDIO_BIENVENIDA_NOTEBOOKLM.pdf",
        "Guía 1.1 · Audio de Bienvenida en NotebookLM",
        "CHECKLIST · PASO 1.1 · NOTEBOOKLM",
        "1.1 Audio de Bienvenida al Centro (NotebookLM)",
        "Crea un resumen en voz clara y cercana (1 minuto) presentando el Centro de Mayores Santa Eugenia.",
        PURPLE, PURPLE_BG, PURPLE_BD,
        [
            "Entra en <b>https://notebooklm.google.com/</b> con tu cuenta de Google.",
            "Pulsa <b>«+ Nuevo cuaderno»</b>.",
            "Añade como fuente un texto breve (o copia el texto de abajo en <b>«Texto copiado»</b>) con los talleres, excursiones, cafetería y horarios del centro.",
            "En el panel derecho (<b>Studio</b>), pulsa <b>«Resumen de audio»</b> (<i>Audio Overview</i>) y elige idioma <b>Español</b>.",
            "Cuando termine de generarse, pulsa <b>Descargar</b> (archivo <b>.wav</b> o <b>.mp3</b>) y guárdalo con el nombre <b>1_voz_bienvenida</b>.",
            "Sube ese archivo a la tarea de <b>Google Classroom</b>."
        ],
        "Texto/instrucción para copiar en NotebookLM",
        "«Prepara una bienvenida muy cálida, clara y breve (máximo 1 minuto) al Centro de Mayores Santa Eugenia de Madrid.<br/><br/>Explica con tono cercano y ritmo pausado que en nuestra web se pueden consultar: excursiones, clases y talleres, menú semanal de la cafetería, normas del centro, guías útiles paso a paso y el rincón de juegos.<br/><br/>No uses tecnicismos ni nombres personales ni teléfonos privados.»",
        "Si el audio sale muy largo, pulsa en personalizar antes de generar y escribe: «Solo 1 minuto, tono cercano y sin saludos repetidos».",
        "1 archivo de voz de bienvenida (MP3/WAV) listo para combinar con el vídeo y la música."
    )

    build_one(
        "18B_GUIA_1_2_VIDEO_CORTO_FLOW.pdf",
        "Guía 1.2 · Vídeo Corto en Google Flow",
        "CHECKLIST · PASO 1.2 · GOOGLE FLOW VÍDEO",
        "1.2 Vídeo Corto de Bienvenida (Google Flow)",
        "Genera un clip cinematográfico luminoso (sin subir fotos) en labs.google/flow.",
        BLUE, BLUE_BG, BLUE_BD,
        [
            "Entra en <b>https://labs.google/flow</b> (<b>NO</b> entres en Flow TV).",
            "Pulsa <b>«+ New project»</b> (Nuevo proyecto).",
            "Pega el prompt de abajo en el cuadro de texto (escena y cámara van en el mismo mensaje; no hace falta subir imagen).",
            "Revisa la vista previa del vídeo corto generado (consume ~12 créditos de los 50 diarios).",
            "Pulsa <b>Descargar</b> y guarda el archivo como <b>2_video_bienvenida.mp4</b>.",
            "Súbelo a la tarea de <b>Google Classroom</b>."
        ],
        "Prompt listo para copiar en Google Flow Vídeo",
        "«Plano cinematográfico luminoso y sereno al amanecer de un centro cultural de barrio en Madrid con fachada cálida, árboles verdes y una plaza tranquila con luz natural dorada.<br/><br/>Movimiento muy lento y suave de cámara hacia delante (paneo estable), personas mayores sonriendo y paseando relajadas a lo lejos.<br/><br/>Estilo realista natural, colores cálidos, sin texto en pantalla, sin logotipos y sin marcas de agua.»",
        "Haz máximo 2 o 3 pruebas al día para no agotar los créditos diarios gratis de Google Flow.",
        "1 vídeo corto luminoso en formato MP4 listo para la postal animada de Bienvenida."
    )

    build_one(
        "18C_GUIA_1_3_MUSICA_FONDO_LYRIA_4.pdf",
        "Guía 1.3 · Música de Fondo en Lyria 4",
        "CHECKLIST · PASO 1.3 · GOOGLE AI STUDIO (LYRIA 4)",
        "1.3 Música de Fondo (Google AI Studio · Lyria 4)",
        "Crea una música instrumental alegre y suave (30 segundos) sin voz para acompañar la bienvenida.",
        AMBER, AMBER_BG, AMBER_BD,
        [
            "Entra en <b>https://aistudio.google.com/</b> (<b>NO</b> entres por labs.google/flow para música).",
            "En el menú de la izquierda, pulsa <b>«Audio»</b>.",
            "Elige el modelo <b>«Lyria 4»</b>.",
            "Pega el prompt musical de abajo (sin subir ninguna imagen ni audio) y pulsa generar.",
            "Escucha la melodía y pulsa <b>Descargar</b> guardándola como <b>3_musica_bienvenida.mp3</b>.",
            "Sube los <b>3 archivos</b> juntos (<b>1_voz_bienvenida</b>, <b>2_video_bienvenida.mp4</b> y <b>3_musica_bienvenida.mp3</b>) a la tarea de <b>Google Classroom</b>."
        ],
        "Prompt musical listo para copiar en Lyria 4",
        "«Instrumental only, 30 seconds, warm joyful acoustic welcome music for a Madrid community senior center.<br/><br/>Gentle nylon-string Spanish guitar, soft piano melody, light warm strings, steady relaxed tempo (92 BPM).<br/><br/>Bright, friendly, calm and timeless atmosphere, NO vocals, NO heavy drums, NO loud cinematic trailer hits, NO modern electronic beats.»",
        "Si te gusta el resultado, bájalo enseguida. Si dice «palabras sensibles», evita nombres de personas o grupos famosos en el texto.",
        "1 archivo de música suave (MP3) + entrega final de los 3 archivos en Google Classroom."
    )


if __name__ == "__main__":
    main()
