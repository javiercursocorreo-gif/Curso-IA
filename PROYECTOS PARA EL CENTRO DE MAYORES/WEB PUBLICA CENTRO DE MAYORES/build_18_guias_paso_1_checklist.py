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
            "Entra en <a href='https://notebooklm.google.com/' color='#1D4ED8'><u><b>https://notebooklm.google.com/</b></u></a> con tu cuenta de Google.",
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
        "GUÍA PASO A PASO · PASO 1.2 · GOOGLE FLOW VÍDEO",
        "1.2 Vídeo Corto de Bienvenida (Google Flow)",
        "Busca la foto real del Centro de Mayores Santa Eugenia, súbela a labs.google/flow y anímala con personas llegando (~8 s fijos).",
        BLUE, BLUE_BG, BLUE_BD,
        [
            "Abre <b>Google</b>, busca <b>«Centro Municipal de Mayores Santa Eugenia Madrid»</b>, pincha en la pestaña <b>«Imágenes»</b> y verás la primera foto del Ayuntamiento de Madrid.",
            "Descarga la imagen (si te sale <b>Guardar imagen</b>, déjala en la carpeta <b>Descargas</b> sin cambiar de sitio para encontrarla rápido). Comprueba que no salgan caras en primer plano.",
            "Entra en <a href='https://labs.google/flow' color='#1D4ED8'><u><b>https://labs.google/flow</b></u></a> (<b>NO</b> entres en Flow TV) y pulsa <b>«+ New project»</b>.",
            "Pulsa el botón <b>«+»</b> (modo <b>Frames to Video</b>) y sube la imagen desde tu carpeta <b>Descargas</b> como fotograma inicial.",
            "Pega el prompt de abajo y genera el vídeo. Luego te volverá a pedir <b>Aprobar</b>. Recuerda: <b>la duración es fija (~8 segundos por clip)</b> y consume ~12 créditos de los 50 diarios.",
            "Descarga el vídeo generado (<b>2_video_bienvenida.mp4</b>) y súbelo luego con los otros 2 archivos en el paso <b>1.4</b>."
        ],
        "Prompt listo para copiar en Google Flow Vídeo (fachada real + gente + 16:9 sin bordes negros)",
        "«Movimiento de cámara lento, suave y cinematográfico acercándose hacia la entrada de este mismo edificio, con nitidez HD realista y luz natural de mañana soleada. Formato panorámico 16:9 completo de borde a borde: amplía y continúa de forma natural la fachada, el cielo, los árboles, el césped y la acera roja hacia la izquierda y la derecha para rellenar todo el plano, SIN franjas negras ni bordes a los lados.<br/><br/>Mantén exactamente iguales la fachada, la banda azul superior, los ventanales verdes de la planta baja, la acera roja y la arquitectura del edificio, PERO sustituye la antigua puerta manual por una moderna puerta automática corredera de cristal con MARCO BLANCO integrada exactamente A RAS DE LA FACHADA original (en el mismo plano que los ventanales verdes, SIN sobresalir hacia delante ni añadir ningún cajón o porche exterior). Añade exactamente tres personas mayores españolas (de unos 65 a 75 años) que caminan juntas por la acera roja directamente hacia la entrada: la puerta automática de marco blanco se abre sola suavemente y las tres personas cruzan el umbral y ENTRAN dentro del edificio antes de terminar el vídeo.<br/><br/>Luz cálida de mañana soleada, suave brisa moviendo las ramas de los árboles, vídeo realista natural, SIN texto en pantalla, SIN logotipos y SIN parpadeos.»",
        "La foto del Ayuntamiento es cuadrada/pequeña y al meterla en 16:9 pueden aparecer dos franjas negras a los lados: el prompt ya le ordena a Google Flow rellenar los laterales con la propia escena para que no salgan bordes negros (~8 s fijos).",
        "1 vídeo corto realista (~8 s) con la fachada real del Centro de Mayores Santa Eugenia listo para el montaje final."
    )

    build_one(
        "18C_GUIA_1_3_MUSICA_FONDO_LYRIA_4.pdf",
        "Guía 1.3 · Música de Fondo en Lyria 4",
        "CHECKLIST · PASO 1.3 · GOOGLE AI STUDIO (LYRIA 4)",
        "1.3 Música de Fondo (Google AI Studio · Lyria 4)",
        "Crea una música instrumental alegre y suave (30 segundos) sin voz para acompañar la bienvenida.",
        AMBER, AMBER_BG, AMBER_BD,
        [
            "Entra en <a href='https://aistudio.google.com/' color='#1D4ED8'><u><b>https://aistudio.google.com/</b></u></a> (<b>NO</b> entres por labs.google/flow para música).",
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

    build_one(
        "18D_GUIA_2_2_REVISAR_TEXTO_GEMINI.pdf",
        "Guía 2.2 · Redactar y revisar textos con Gemini",
        "GUÍA PASO A PASO · PASO 2.2 · GEMINI",
        "2.2 Redactar o revisar el texto con Gemini",
        "Convierte apuntes sueltos en un texto claro, corto y fácil de leer antes de pegarlo en el Formulario.",
        BLUE, BLUE_BG, BLUE_BD,
        [
            "Entra en <a href='https://gemini.google.com/' color='#1D4ED8'><u><b>https://gemini.google.com/</b></u></a>.",
            "Copia y pega el prompt de abajo sustituyendo lo que está entre corchetes por tus datos reales.",
            "Lee el resultado en voz alta: comprueba que no falte fecha, hora, lugar ni precio (y que NO haya DNI ni teléfonos privados).",
            "Pulsa <b>Copiar</b> en la respuesta de Gemini y pégala en el <b>Formulario de entrada de datos</b>."
        ],
        "Prompt listo para copiar en Gemini",
        "«Reescribe este aviso para la web del Centro de Mayores Santa Eugenia. Usa frases cortas, letra clara, tono amable y sin tecnicismos. Pon al principio un título atractivo de máximo 8 palabras y luego los datos clave en lista.<br/><br/>Mis datos: [pega aquí tus apuntes de excursión, taller, menú o norma].»",
        "Si te queda muy largo, dile a Gemini: «Acórtalo a la mitad para que quepa en una pantalla de móvil».",
        "Un texto limpio, claro y listo para copiar y pegar en el Formulario de entrada de datos."
    )

    build_one(
        "18E_GUIA_2_3_ENVIAR_RGPD_Y_CODIGO.pdf",
        "Guía 2.3 · Código de clase, RGPD y envío seguro",
        "GUÍA PASO A PASO · PASO 2.3 · SEGURIDAD Y ENVÍO",
        "2.3 Código de clase, casilla RGPD y envío",
        "Qué comprobar antes de pulsar Enviar Propuesta al Profesor.",
        GREEN, GREEN_BG, GREEN_BD,
        [
            "Revisa que NO has escrito <b>DNI, dirección postal, teléfono personal, email privado ni datos médicos</b> de nadie.",
            "En el campo <b>Otros detalles o notas libres</b>, si ves que falta o sobra algún campo en el formulario, apúntalo ahí para que el profesor lo cambie.",
            "Escribe el <b>Código de clase</b> que indique el profesor en la pizarra.",
            "Marca la <b>casilla RGPD</b> y pulsa <b>Enviar Propuesta al Profesor</b>.",
            "Espera a ver el <b>mensaje verde de confirmación</b> (tu propuesta queda pendiente de revisión antes de salir en la web)."
        ],
        "Lista rápida de revisión (antes de enviar)",
        "✓ Título claro y corto.<br/>✓ Sin datos personales privados (DNI, móviles, fotos sin permiso).<br/>✓ Código de clase escrito.<br/>✓ Casilla RGPD marcada.<br/>✓ Mensaje verde recibido.",
        "Nada se publica automáticamente: todo pasa primero por la revisión del profesor para que la web sea 100 % segura.",
        "Envío registrado correctamente y a la espera de publicación en la Web Pública."
    )

    build_one(
        "18F_GUIA_3_3_SUBIR_FOTO_CLASSROOM.pdf",
        "Guía 3.3 · Descargar y entregar la foto en Classroom",
        "GUÍA PASO A PASO · PASO 3.3 · ENTREGA",
        "3.3 Descargar y subir la foto a Classroom",
        "Cómo guardar la imagen con buen nombre y entregarla sin errores.",
        AMBER, AMBER_BG, AMBER_BD,
        [
            "Pulsa <b>Descargar</b> sobre la imagen horizontal (16:9) que has creado en Nano Banana 3.",
            "Comprueba en tu carpeta <b>Descargas</b> que el archivo se abre bien y no tiene texto raro ni marcas de agua.",
            "Cámbiale el nombre a algo claro en minúsculas y sin espacios (ejemplo: <b>excursion-toledo.jpg</b> o <b>cafeteria-menu.jpg</b>).",
            "Entra en <b>Google Classroom</b> → tarea de la Web del Centro de Mayores → <b>+ Añadir o crear</b> → <b>Archivo</b> → elige tu foto y pulsa <b>Entregar</b>."
        ],
        "Ejemplo de nombres correctos vs. nombres a evitar",
        "✓ Correctos: <b>taller-pintura.jpg</b>, <b>excursion-segovia.jpg</b>, <b>normas-entrada.jpg</b>.<br/><br/>✗ Evitar: <b>Imagen de WhatsApp 2026-12-31 (3).jpg</b> (largo, con espacios y paréntesis).",
        "Un nombre corto sin tildes ni espacios hace que la web cargue la foto a la primera en todos los móviles.",
        "Foto descargada, bien nombrada y entregada en la tarea de Classroom."
    )

    build_one(
        "18G_GUIA_4_1_REDACTAR_GUIA_PRACTICA_GEMINI.pdf",
        "Guía 4.1 · Crear una guía práctica sencilla con Gemini",
        "GUÍA PASO A PASO · PASO 4.1 · GEMINI",
        "4.1 Redactar una guía práctica sencilla",
        "Cómo pedir a Gemini una mini-guía de ayuda (cita médica, evitar estafas, transporte) en pasos muy claros.",
        BLUE, BLUE_BG, BLUE_BD,
        [
            "Entra en <a href='https://gemini.google.com/' color='#1D4ED8'><u><b>https://gemini.google.com/</b></u></a>.",
            "Elige un tema útil para los compañeros del centro (ej.: pedir cita médica, detectar mensajes falsos, usar el abono transporte).",
            "Pega el prompt de abajo en Gemini y revisa que todos los pasos sean reales y fáciles de seguir.",
            "Guarda el texto limpio (puedes copiarlo al Formulario o llevarlo al paso <b>4.2</b> para ponerle voz)."
        ],
        "Prompt listo para copiar en Gemini",
        "«Crea una guía muy sencilla de máximo 6 pasos numerados para personas mayores de 65 años sobre: [escribe aquí el tema, por ejemplo: cómo reconocer un SMS falso del banco].<br/><br/>Usa frases cortas, lenguaje cotidiano de España, cero palabras técnicas y termina con un consejo claro de seguridad.»",
        "Siempre comprueba en clase que los pasos y teléfonos oficiales (012, 112, etc.) sean reales antes de publicarlos.",
        "Una guía breve de 5–6 pasos lista para la sección Guías de Ayuda y para locutarla en el paso 4.2."
    )

    build_one(
        "18H_GUIA_4_2_LOCUCION_AI_STUDIO.pdf",
        "Guía 4.2 · Crear la locución clara en Google AI Studio",
        "GUÍA PASO A PASO · PASO 4.2 · GOOGLE AI STUDIO",
        "4.2 Crear la locución en español (AI Studio)",
        "Convierte tu guía escrita en un audio de voz clara y pausada para poder escucharla sin leer.",
        PURPLE, PURPLE_BG, PURPLE_BD,
        [
            "Entra en <a href='https://aistudio.google.com/' color='#1D4ED8'><u><b>https://aistudio.google.com/</b></u></a> con tu cuenta de Google.",
            "En el menú de la izquierda, entra en la sección de <b>Audio / Speech</b> (generación de voz).",
            "Elige una voz natural en <b>español de España</b> y ritmo pausado.",
            "Pega el texto de tu guía (del paso 4.1) y añade la indicación de tono de abajo.",
            "Escucha el audio completo, pulsa <b>Descargar</b> (MP3/WAV) y súbelo a <b>Google Classroom</b>."
        ],
        "Indicación de estilo de voz para pegar arriba del texto",
        "«Lee este texto en español de España con voz cálida, tranquila, muy clara y pausada, haciendo pequeñas pausas entre cada paso numerado, pensada para personas mayores de 65 años.»",
        "Evita textos demasiado largos: entre 30 y 60 segundos se escucha mucho más cómodo en el móvil.",
        "Un archivo de audio claro en español listo para acompañar la guía en la Web Pública."
    )


if __name__ == "__main__":
    main()
