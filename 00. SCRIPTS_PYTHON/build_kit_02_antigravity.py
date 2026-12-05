#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador del Kit 02 de Alumnos (WORKSPACE-ANTIGRAVITY-PLANTILLA.zip)
y espejo público core_vivo/ para GitHub Pages (Sistema en 3 Capas).
Uso: python3 build_kit_02_antigravity.py
"""
import os
import shutil
import tempfile
import zipfile

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
CURSO_IA_DIR = os.path.dirname(SCRIPTS_DIR)
ROOT_DIR = os.path.dirname(CURSO_IA_DIR)
DEST_DIR = os.path.join(CURSO_IA_DIR, "CLASES", "7. MAPA_GESTION_PROYECTO_CON_IA")
ZIP_FILE = os.path.join(DEST_DIR, "MI_ESPACIO_ANTIGRAVITY.zip")
CORE_VIVO_DIR = os.path.join(DEST_DIR, "core_vivo")

VERSION_LINE = "1.5|05/12/2026|Regla de escritura segura de archivos (Windows/Mac y nube)"

ALUMNO_RULES = """# REGLAS MAESTRAS DEL WORKSPACE (ANTIGRAVITY IDE · ALUMNOS)

## 1. MODO DE TRABAJO LIMPIO Y SIN INTERRUPCIONES
- Trabaja de forma directa y clara, sin rodeos ni ventanas de confirmación innecesarias.
- Nunca expongas bloques largos de código si el alumno pide una herramienta visual: entrega vistas previas interactivas o archivos listos para abrir.
- En cambios complejos, sigue el patrón **Scout ➔ Maker ➔ Checker** (inspecciona primero, edita después y verifica enlaces/sintaxis antes de entregar).

## 2. FLUJO DIARIO EN ANTIGRAVITY IDE
- Trabaja siempre abriendo directamente tu carpeta raíz (`File > Open Folder...`) sin crear proyectos paralelos.
- Cuando un chat se llene mucho de contexto, abre un **chat nuevo (`+ New Chat`)** para mantener máxima velocidad.
- Puedes usar `/btw` para consultas rápidas laterales sin ensuciar el hilo principal.
- Prioriza modelos rápidos (**Hydrogen / Neon**) para el día a día y reserva modelos pesados para arquitectura compleja.

## 3. SKILLS MODULARES (`.agents/skills/`) Y PODA (NIVEL 6)
- Este espacio incluye Skills reutilizables que se activan automáticamente por contexto:
  - `roast-room`: consejo crítico multi-experto (Modo A expertos reales / Modo B 5 arquetipos universales).
  - `verifica`: auditoría factual con fuentes primarias (fechas, precios, límites, compatibilidades).
  - `relevo`: empaquetado autónomo para cambiar de IA o abrir chat limpio sin perder decisiones.
- Evita acumular Skills redundantes que no uses; mantén la carpeta limpia (*Zero-Noise*).

## 4. SEGURIDAD Y «SOLO BORRADORES»
- Si conectas correo o herramientas externas, crea **únicamente borradores** para revisión humana previa.
- Nunca inventes datos ni URLs; separa siempre hechos verificados de suposiciones.

## 5. ACTUALIZACIÓN VIVA DEL CORE (CAPA 2 BAJO DEMANDA)
- Cuando el alumno diga **"Actualiza mi Core"** o **"Comprueba actualizaciones del Core"**, ejecuta `python3 CORE/actualizar_core_antigravity.py` y resume en 2 líneas qué novedades se han aplicado (sin tocar jamás `MIS_PROYECTOS/`).

## 6. ESCRITURA SEGURA DE ARCHIVOS (WINDOWS / MAC Y NUBE)
- Al generar documentos o binarios (`.pdf`, `.docx`, `.xlsx`, imágenes), escríbelos primero en un temporal o en memoria y muévelos al destino final solo cuando estén completos (nunca crees archivos vacíos con `>` antes de validar).
- En Windows, si el archivo destino está abierto y bloqueado por un visor, no reintentes sobrescribirlo ni dejes temporales: avisa al alumno para que cierre el visor o guarda una nueva versión (`_v2`).
- Verifica siempre que el archivo final tiene tamaño > 0 bytes y estructura válida antes de entregarlo.
"""

UPDATER_PY = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
\"\"\"
Actualizador del Core Vivo para Antigravity IDE.
Actualiza únicamente AGENTS.md, GEMINI.md y .agents/skills/ desde GitHub Pages,
sin tocar jamás MIS_PROYECTOS/ ni archivos personales del alumno.
Uso: python3 CORE/actualizar_core_antigravity.py [--forzar]
\"\"\"
import argparse
import os
import urllib.request

BASE_URL = (
    "https://javiercursocorreo-gif.github.io/Curso-IA/CLASES/"
    "7.%20MAPA_GESTION_PROYECTO_CON_IA/core_vivo"
)
CORE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(CORE_DIR) if os.path.basename(CORE_DIR) == "CORE" else CORE_DIR

ARCHIVOS_CORE = [
    "AGENTS.md",
    "GEMINI.md",
    ".agents/skills/roast-room/SKILL.md",
    ".agents/skills/verifica/SKILL.md",
    ".agents/skills/relevo/SKILL.md",
]


def descargar_texto(url):
    req = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")


def leer_version_local():
    p = os.path.join(CORE_DIR, "VERSION_CORE.txt")
    if not os.path.exists(p):
        p = os.path.join(BASE_DIR, "VERSION_CORE.txt")
    if not os.path.exists(p):
        return ""
    with open(p, "r", encoding="utf-8") as f:
        return f.read().strip()


def main():
    parser = argparse.ArgumentParser(description="Actualiza el Core Vivo de Antigravity")
    parser.add_argument("--forzar", action="store_true", help="Fuerza la descarga aunque la versión coincida")
    args = parser.parse_args()

    try:
        remota = descargar_texto(f"{BASE_URL}/VERSION_CORE.txt").strip()
    except Exception as exc:
        print(f"[AVISO] No se pudo consultar GitHub Pages: {exc}")
        return

    local = leer_version_local()
    if not args.forzar and remota == local:
        print(f"[OK] Tu Core Antigravity ya está en la última versión ({remota.split('|')[0]}).")
        return

    print(f"[ACTUALIZANDO] Nueva versión disponible: {remota}")
    actualizados = 0
    for rel in ARCHIVOS_CORE:
        destino = os.path.join(BASE_DIR, rel)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        try:
            contenido = descargar_texto(f"{BASE_URL}/{rel}")
            with open(destino, "w", encoding="utf-8") as f:
                f.write(contenido)
            actualizados += 1
            print(f"  + Actualizado: {rel}")
        except Exception as exc:
            print(f"  ! Error descargando {rel}: {exc}")

    version_dst = os.path.join(CORE_DIR, "VERSION_CORE.txt") if os.path.basename(CORE_DIR) == "CORE" else os.path.join(BASE_DIR, "VERSION_CORE.txt")
    with open(version_dst, "w", encoding="utf-8") as f:
        f.write(remota + "\\n")

    print(f"[LISTO] {actualizados} ficheros del Core actualizados sin tocar tus proyectos.")


if __name__ == "__main__":
    main()
"""

BAT_AUTO = """@echo off
echo Programando actualizacion automatica diaria del Core Antigravity (09:00 y al iniciar sesion)...
set "SCRIPT=%~dp0actualizar_core_antigravity.py"
schtasks /Create /TN "AntigravityCoreVivo_Diario" /TR "python \\"%SCRIPT%\\"" /SC DAILY /ST 09:00 /F >nul 2>&1
schtasks /Create /TN "AntigravityCoreVivo_Inicio" /TR "python \\"%SCRIPT%\\"" /SC ONLOGON /F >nul 2>&1
python "%SCRIPT%"
echo [OK] Actualizacion automatica activada (0 tokens).
pause
"""

CMD_MAC = """#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
PLIST="$HOME/Library/LaunchAgents/com.antigravity.corevivo.plist"
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.antigravity.corevivo</string>
  <key>ProgramArguments</key><array><string>/usr/bin/python3</string><string>$DIR/actualizar_core_antigravity.py</string></array>
  <key>RunAtLoad</key><true/>
  <key>StartCalendarInterval</key><dict><key>Hour</key><integer>9</integer><key>Minute</key><integer>0</integer></dict>
</dict>
</plist>
EOF
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
/usr/bin/python3 "$DIR/actualizar_core_antigravity.py"
echo "[OK] Actualizacion automatica diaria (09:00 y arranque) activada."
"""


def build_kit():
    temp_dir = tempfile.mkdtemp(prefix="kit_antigravity_")
    try:
        os.makedirs(os.path.join(temp_dir, "MIS_PROYECTOS"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "CORE"), exist_ok=True)
        with open(os.path.join(temp_dir, "MIS_PROYECTOS", "LEEME.txt"), "w", encoding="utf-8") as f:
            f.write("Guarda aquí tus carpetas y proyectos personales. El actualizador del Core nunca tocará esta carpeta.\n")
        ejercicios_pdf = os.path.join(DEST_DIR, "EJERCICIOS_MANEJO_FICHEROS_PROMPTS.pdf")
        if os.path.exists(ejercicios_pdf):
            shutil.copy2(ejercicios_pdf, os.path.join(temp_dir, "MIS_PROYECTOS", "EJERCICIOS_MANEJO_FICHEROS_PROMPTS.pdf"))

        for fname in ("AGENTS.md", "GEMINI.md"):
            with open(os.path.join(temp_dir, fname), "w", encoding="utf-8") as f:
                f.write(ALUMNO_RULES)

        with open(os.path.join(temp_dir, "CORE", "VERSION_CORE.txt"), "w", encoding="utf-8") as f:
            f.write(VERSION_LINE + "\n")

        with open(os.path.join(temp_dir, "CORE", "actualizar_core_antigravity.py"), "w", encoding="utf-8") as f:
            f.write(UPDATER_PY)

        for skill in ("roast-room", "verifica", "relevo"):
            src_skill = os.path.join(ROOT_DIR, ".agents", "skills", skill, "SKILL.md")
            dst_skill = os.path.join(temp_dir, ".agents", "skills", skill, "SKILL.md")
            os.makedirs(os.path.dirname(dst_skill), exist_ok=True)
            shutil.copy2(src_skill, dst_skill)

        if os.path.exists(ZIP_FILE):
            os.remove(ZIP_FILE)
        with zipfile.ZipFile(ZIP_FILE, "w", zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(temp_dir):
                for file in files:
                    abs_path = os.path.join(root, file)
                    rel_path = os.path.relpath(abs_path, temp_dir)
                    zipf.write(abs_path, rel_path)
        print(f"✅ Kit 02 ZIP generado: {ZIP_FILE}")

        if os.path.exists(CORE_VIVO_DIR):
            shutil.rmtree(CORE_VIVO_DIR)
        for rel in (
            "AGENTS.md",
            "GEMINI.md",
            ".agents/skills/roast-room/SKILL.md",
            ".agents/skills/verifica/SKILL.md",
            ".agents/skills/relevo/SKILL.md",
        ):
            dst = os.path.join(CORE_VIVO_DIR, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(temp_dir, rel), dst)
        shutil.copy2(os.path.join(temp_dir, "CORE", "VERSION_CORE.txt"), os.path.join(CORE_VIVO_DIR, "VERSION_CORE.txt"))
        shutil.copy2(os.path.join(temp_dir, "CORE", "actualizar_core_antigravity.py"), os.path.join(CORE_VIVO_DIR, "actualizar_core_antigravity.py"))
        print(f"✅ Carpeta Core Vivo publicada: {CORE_VIVO_DIR}")
    finally:
        shutil.rmtree(temp_dir)


if __name__ == "__main__":
    build_kit()
