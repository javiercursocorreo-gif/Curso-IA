#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera las 4 fichas PDF oficiales (1 página Letter, formato senior +65):
1. COD-004B (Sesión 04): Cuadernos de Leonardo da Vinci en 3D (Three.js, sin código intermedio)
2. COD-005B (Sesión 05): Simulador 3D Motor de 4 Tiempos (Three.js, sin código intermedio)
3. INFO-012 (Sesión 06): Seguridad Digital Práctica para Alumnos
4. NIV-006B (Sesión 06): Traductor y Resumen de Informes Médicos en 1 Página
"""
import os
import shutil

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
CURSO_IA_DIR = os.path.dirname(SCRIPTS_DIR)
SESS_DIR = os.path.join(
    CURSO_IA_DIR,
    "CLASES",
    "EXPORTACION_FICHAS_CLASSROOM_PDF",
    "100. [SESSIONS] TERNAS_LISTAS_PARA_CLASSROOM",
)
INFO_DIR = os.path.join(
    CURSO_IA_DIR,
    "CLASES",
    "15. [INFO] BLOQUE_15_INFOGRAFIAS_Y_NOVEDADES_IA",
    "Lote_01_al_20",
)


def esc(text):
    text = str(text)
    text = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    repl = {
        "á": "\xe1", "é": "\xe9", "í": "\xed", "ó": "\xf3", "ú": "\xfa",
        "Á": "\xc1", "É": "\xc9", "Í": "\xcd", "Ó": "\xd3", "Ú": "\xda",
        "ñ": "\xf1", "Ñ": "\xd1", "ü": "\xfc", "Ü": "\xdc",
        "«": "<<", "»": ">>", "•": "-", "—": "-", "–": "-",
        "º": "\xb0", "ª": "\xaa", "¿": "\xbf", "¡": "\xa1",
        "➔": "->", "→": "->", "’": "'", "‘": "'", "“": '"', "”": '"',
    }
    for k, v in repl.items():
        text = text.replace(k, v)
    return text


def wrap_lines(text, max_chars):
    out = []
    for para in str(text).split("\n"):
        para = para.strip()
        if not para:
            continue
        cur, cur_len = [], 0
        for w in para.split(" "):
            if not w:
                continue
            add = len(w) + (1 if cur else 0)
            if cur_len + add > max_chars and cur:
                out.append(" ".join(cur))
                cur = [w]
                cur_len = len(w)
            else:
                cur.append(w)
                cur_len += add
        if cur:
            out.append(" ".join(cur))
    return out


def write_single_page_pdf(out_path, badge, title, subtitle, blocks, footer):
    W, H, M = 612, 792, 40
    cmds = []

    cmds.append("0.06 0.14 0.30 rg")
    cmds.append(f"{M} {H - 92} {W - 2*M} 60 re f")
    cmds.append("0.35 0.72 0.98 rg BT /F2 8.8 Tf")
    cmds.append(f"{M + 16} {H - 48} Td ({esc(badge)}) Tj ET")
    cmds.append("1 1 1 rg BT /F2 14.5 Tf")
    cmds.append(f"{M + 16} {H - 66} Td ({esc(title)}) Tj ET")
    cmds.append("0.78 0.88 1.0 rg BT /F1 9.2 Tf")
    cmds.append(f"{M + 16} {H - 82} Td ({esc(subtitle)}) Tj ET")

    y = H - 108
    for sec_title, body_text, accent in blocks:
        lines = wrap_lines(body_text, 82)
        bh = 26 + len(lines) * 13.5 + 8
        cmds.append("0.98 0.99 1.0 rg")
        cmds.append(f"{M} {y - bh} {W - 2*M} {bh} re f")
        cmds.append("0.78 0.84 0.92 RG 0.8 w")
        cmds.append(f"{M} {y - bh} {W - 2*M} {bh} re S")
        cmds.append(f"{accent} rg")
        cmds.append(f"{M} {y - bh} 5 {bh} re f")

        cmds.append(f"{accent} rg BT /F2 10.5 Tf")
        cmds.append(f"{M + 14} {y - 18} Td ({esc(sec_title)}) Tj ET")

        py = y - 34
        cmds.append("0.12 0.16 0.22 rg")
        for line in lines:
            cmds.append("BT /F1 9.6 Tf")
            cmds.append(f"{M + 14} {py} Td ({esc(line)}) Tj ET")
            py -= 13.5

        y -= (bh + 12)

    cmds.append("0.42 0.48 0.56 rg BT /F1 8.5 Tf")
    cmds.append(f"{M} 24 Td ({esc(footer)}) Tj ET")

    stream = "\n".join(cmds).encode("latin-1", "replace")
    objs = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        f"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>\nendobj\n".encode("latin-1"),
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n",
        b"5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n",
        f"6 0 obj\n<< /Length {len(stream)} >>\nstream\n".encode("latin-1") + stream + b"\nendstream\nendobj\n",
    ]
    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objs:
        offsets.append(len(out))
        out.extend(obj)
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("latin-1"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
    out.extend(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("latin-1"))

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(out)
    if os.path.getsize(tmp) <= 0:
        raise RuntimeError(f"PDF vacío: {out_path}")
    shutil.move(tmp, out_path)
    print(f"✅ PDF generado ({os.path.getsize(out_path)} bytes): {out_path}")


def main():
    # 1. COD-004B (Sesión 04)
    write_single_page_pdf(
        os.path.join(SESS_DIR, "04_Sesion", "4. COD-004B_Taller_Maquinas_Da_Vinci_3D_con_Gemini.pdf"),
        "SESIÓN 04 · COD-004B · VISUALIZACIÓN DIRECTA EN CANVAS",
        "Taller 3D: Cuadernos de Leonardo da Vinci en Acción",
        "Cero código intermedio · Explora en 3D los inventos del Códice Atlántico directamente en pantalla",
        [
            ("PASO 1 · COPIA ESTE PROMPT EN GEMINI (MODO VISTA PREVIA / CANVAS)",
             "Diseña y ejecuta directamente en pantalla (en modo vista previa interactiva / Canvas) un museo 3D en Three.js con 3 inventos de los cuadernos de Leonardo da Vinci: 1) Tornillo Aéreo (1489), 2) Puente Autoportante sin clavos y 3) Grúa Giratoria de Engranajes. Incluye botones para cambiar de máquina, animación en movimiento, giro con ratón o dedo y un panel lateral explicando cómo funciona cada una. Muestra directamente el visor 3D sin obligarme a revisar el código fuente.",
             "0.12 0.45 0.82"),
            ("PASO 2 · DIÁLOGO Y 3 PREGUNTAS CLAVE PARA HACERLE A GEMINI",
             "1) ¿Por qué el Tornillo Aéreo de Leonardo no pudo volar en el siglo XV aunque el principio era brillante? 2) ¿Cómo consigue mantenerse en pie el puente autoportante sin un solo clavo ni cuerda? 3) ¿Qué ventajas tiene estudiar los cuadernos históricos en 3D frente a ver solo un dibujo en papel?",
             "0.08 0.52 0.36"),
            ("COPIA DE RESPALDO OFICIAL GARANTADA (BKP EN EL MAPA)",
             "En el mapa de la Sesión 04 tienes el botón 'Ver Cuadernos Da Vinci 3D (BKP)' (SIMULADOR_MAQUINAS_DAVINCI_3D.html) listo para girar y animar las 3 máquinas al instante.",
             "0.45 0.25 0.72"),
        ],
        "CURSO DE INTELIGENCIA ARTIFICIAL (+65) · Ficha COD-004B (Sesión 04)"
    )

    # 2. COD-005B (Sesión 05)
    write_single_page_pdf(
        os.path.join(SESS_DIR, "05_Sesion", "4. COD-005B_Taller_Motor_4_Tiempos_3D_con_Gemini.pdf"),
        "SESIÓN 05 · COD-005B · VISUALIZACIÓN DIRECTA EN CANVAS",
        "Taller 3D: El Motor de 4 Tiempos (Paso a Paso)",
        "Cero código intermedio · Abre la maqueta interactiva directamente en Gemini Canvas o usa el BKP",
        [
            ("PASO 1 · COPIA ESTE PROMPT EN GEMINI (MODO VISTA PREVIA / CANVAS)",
             "Diseña y ejecuta directamente en pantalla (en modo vista previa interactiva / Canvas) un simulador 3D en Three.js de un motor de 4 tiempos con cilindro transparente, pistón, biela, cigüeñal, válvulas de admisión/escape y bujía con chispa. Incluye botones para saltar a las 4 fases (1. Admisión, 2. Compresión, 3. Explosión, 4. Escape), control de velocidad y botón Pausa. Muestra directamente el simulador en funcionamiento sin obligarme a revisar el código fuente.",
             "0.12 0.45 0.82"),
            ("PASO 2 · DIÁLOGO Y 3 PREGUNTAS CLAVE PARA HACERLE A GEMINI",
             "1) ¿En cuál de los 4 tiempos se produce realmente la fuerza que mueve el coche y por qué? 2) ¿Qué ocurriría en el motor si la válvula de escape se quedara cerrada? 3) ¿Por qué los motores modernos combinan sensores e IA para ajustar el momento exacto de la chispa?",
             "0.08 0.52 0.36"),
            ("COPIA DE RESPALDO OFICIAL GARANTADA (BKP EN EL MAPA)",
             "Si la red o la vista previa de Canvas tarda en cargar, pulsa en el mapa de la Sesión 05 el botón 'Ver Simulador Motor 4 Tiempos 3D (BKP)' (SIMULADOR_MOTOR_4_TIEMPOS_3D.html) para explorar la maqueta al 100 % al instante.",
             "0.45 0.25 0.72"),
        ],
        "CURSO DE INTELIGENCIA ARTIFICIAL (+65) · Ficha COD-005B (Sesión 05)"
    )

    # 3. INFO-012 (Sesión 06 + Bloque 15)
    info_path = os.path.join(SESS_DIR, "06_Sesion", "1. INFO-012_Seguridad_Digital_Practica_para_Alumnos.pdf")
    write_single_page_pdf(
        info_path,
        "BLOQUE 15 · INFO-012 · SESIÓN 06",
        "Seguridad Digital Práctica en la Era de la IA",
        "4 reglas de oro para proteger tu cuenta Google, tu tablet/móvil y tu router en casa",
        [
            ("1. PROTEGE TU CUENTA DE GOOGLE Y GEMINI",
             "Usa siempre las aplicaciones oficiales (gemini.google.com o la app oficial de Gemini). Nunca metas tu correo ni tu contraseña de Google en páginas o extensiones desconocidas que prometen 'IA gratis o sin límites': pueden provocar el bloqueo de tu cuenta o robar tus datos.",
             "0.12 0.45 0.82"),
            ("2. CUIDADO AL REGALAR UN IPAD, MÓVIL O TABLET ANTIGUA",
             "Antes de regalar o vender un iPad o móvil a un familiar, cierra tu sesión de Apple / Google y borra el dispositivo de fábrica ('Borrar contenido y ajustes'). Si no lo haces, tus fotos privadas y mensajes seguirán llegando al aparato regalado.",
             "0.85 0.45 0.08"),
            ("3. EXTENSIONES FALSAS Y COPIAS EN EL ORDENADOR",
             "No instales complementos ni extensiones en el navegador o en el editor si no las conoces ni las hemos pedido en clase. Si una ventana pide permisos que no entiendes, pulsa Cancelar y pregunta antes.",
             "0.78 0.16 0.24"),
            ("4. TU ROUTER WIFI Y PREGUNTAS PARA DEBATE EN EL AULA",
             "Cambia la contraseña de administrador del router de casa si aún tiene la de fábrica. Debate: 1) ¿Qué comprobarías antes de regalar tu tablet antigua? 2) ¿Por qué nunca debemos usar cuentas compartidas ni trucos externos en Gemini? 3) ¿Qué haces si una web pide conectar tu cuenta Google?",
             "0.08 0.52 0.36"),
        ],
        "CURSO DE INTELIGENCIA ARTIFICIAL (+65) · Ficha INFO-012 (Sesión 06)"
    )
    os.makedirs(INFO_DIR, exist_ok=True)
    shutil.copy2(info_path, os.path.join(INFO_DIR, "INFO-012_Seguridad_Digital_Practica_para_Alumnos.pdf"))

    # 4. NIV-006B (Sesión 06)
    write_single_page_pdf(
        os.path.join(SESS_DIR, "06_Sesion", "9. NIV-006B_Resumen_Informes_Medicos_1_Pagina.pdf"),
        "SESIÓN 06 · NIV-006B · MICRO-APP DE VIDA REAL (+65)",
        "Traductor y Resumen de Informes Médicos en 1 Página",
        "Cero código intermedio · Prepara tu consulta médica con explicaciones claras y preguntas útiles",
        [
            ("PASO 1 · COPIA ESTE PROMPT EN GEMINI (MODO VISTA PREVIA / CANVAS)",
             "Diseña y ejecuta directamente en pantalla (en modo vista previa interactiva / Canvas) una micro-aplicación en español para personas mayores (+65) con letra grande y botón de lectura por voz que traduzca informes médicos a una sola página en 3 columnas: 1) Qué dice en palabras sencillas, 2) Valores clave a vigilar y 3) 3 preguntas para llevar al médico. Incluye 3 ejemplos reales (analítica, columna y cardiología), botón de imprimir en 1 página y aviso claro de que no sustituye al médico. Muestra la aplicación funcionando sin mostrar código fuente.",
             "0.12 0.45 0.82"),
            ("PASO 2 · DIÁLOGO Y 3 PREGUNTAS CLAVE DE REFLEXIÓN EN EL AULA",
             "1) ¿Por qué es tan importante llevar 3 preguntas concretas anotadas a la consulta médica? 2) ¿Qué datos personales deberías borrar (nombre, DNI) antes de pegar un informe en una IA? 3) ¿Por qué la IA traduce términos pero nunca debe cambiar una dosis ni sustituir al médico?",
             "0.08 0.52 0.36"),
            ("COPIA DE RESPALDO OFICIAL GARANTADA (BKP EN EL MAPA)",
             "En el mapa de la Sesión 06 tienes el botón 'Abrir Traductor Médico (BKP)' (SIMULADOR_RESUMEN_MEDICO_SENIORS.html) con letra grande (18.5 px), voz en español y botón directo de impresión en 1 cara.",
             "0.45 0.25 0.72"),
        ],
        "CURSO DE INTELIGENCIA ARTIFICIAL (+65) · Ficha NIV-006B (Sesión 06)"
    )


if __name__ == "__main__":
    main()
