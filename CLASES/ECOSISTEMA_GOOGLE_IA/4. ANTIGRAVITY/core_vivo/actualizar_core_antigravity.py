#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Actualizador del Core Vivo para Antigravity IDE.
Actualiza únicamente AGENTS.md, GEMINI.md y .agents/skills/ desde GitHub Pages,
sin tocar jamás MIS_PROYECTOS/ ni archivos personales del alumno.
Uso: python3 CORE/actualizar_core_antigravity.py [--forzar]
"""
import argparse
import os
import urllib.request

BASE_URL = (
    "https://javiercursocorreo-gif.github.io/Curso-IA/CLASES/"
    "ECOSISTEMA_GOOGLE_IA/4.%20ANTIGRAVITY/core_vivo"
)
CORE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(CORE_DIR) if os.path.basename(CORE_DIR) == "CORE" else CORE_DIR

ARCHIVOS_CORE = [
    "00_FECHA_ULTIMA_ACTUALIZACION.txt",
    "AGENTS.md",
    "GEMINI.md",
    ".agents/skills/roast-room/SKILL.md",
    ".agents/skills/verifica/SKILL.md",
    ".agents/skills/relevo/SKILL.md",
    ".agents/skills/explicador-animado/SKILL.md",
    "anonimizar_pdf_local.py",
    "etiquetas_anonimizacion.txt",
    "ANONIMIZAR_AQUI.command",
    "ANONIMIZAR_AQUI.bat",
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
        f.write(remota + "\n")

    print(f"[LISTO] {actualizados} ficheros del Core actualizados sin tocar tus proyectos.")


if __name__ == "__main__":
    main()
