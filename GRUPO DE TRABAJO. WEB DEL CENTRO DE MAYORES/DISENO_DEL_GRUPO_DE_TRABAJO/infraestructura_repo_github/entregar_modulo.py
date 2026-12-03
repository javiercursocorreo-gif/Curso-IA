#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Entrega Segura para Alumnos del Laboratorio.
Garantiza que cada alumno solo modifique y suba su carpeta asignada en modulos/.
Uso: python3 entregar_modulo.py --modulo 01_actividades
"""
import argparse
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_git(args):
    return subprocess.run(["git", "-C", BASE_DIR] + args, capture_output=True, text=True)


def main():
    parser = argparse.ArgumentParser(description="Entrega segura de módulo en GitHub")
    parser.add_argument("--modulo", required=True, help="Nombre de tu carpeta dentro de modulos/")
    args = parser.parse_args()

    ruta_modulo = os.path.join(BASE_DIR, "modulos", args.modulo)
    if not os.path.isdir(ruta_modulo):
        print(f"ERROR: No existe la carpeta modulos/{args.modulo}/")
        sys.exit(1)

    status = run_git(["status", "--porcelain"])
    if status.returncode != 0:
        print(f"ERROR git status: {status.stderr}")
        sys.exit(1)

    prefijo = f"modulos/{args.modulo}/"
    ajenos = []
    for line in status.stdout.splitlines():
        path = line[3:].strip().strip('"')
        if path and not path.startswith(prefijo):
            ajenos.append(path)

    if ajenos:
        print("BLOQUEO DE SEGURIDAD: Has modificado archivos fuera de tu carpeta:")
        for p in ajenos:
            print(f"  - {p}")
        print("Deshaz esos cambios antes de entregar para evitar conflictos con otros compañeros.")
        sys.exit(2)

    print(f"1. Sincronizando cambios del laboratorio...")
    pull = run_git(["pull", "--rebase", "origin", "main"])
    if pull.returncode != 0:
        print(pull.stderr)
        sys.exit(1)

    print(f"2. Preparando y subiendo modulos/{args.modulo}/...")
    run_git(["add", prefijo])
    commit = run_git(["commit", "-m", f"Entrega alumno: {args.modulo}"])
    if commit.returncode != 0 and "nothing to commit" not in commit.stdout.lower():
        print(commit.stdout, commit.stderr)
        sys.exit(1)

    push = run_git(["push", "origin", "main"])
    if push.returncode != 0:
        print(push.stderr)
        sys.exit(1)

    print(f"Entrega completada con éxito: modulos/{args.modulo}/")


if __name__ == "__main__":
    main()
