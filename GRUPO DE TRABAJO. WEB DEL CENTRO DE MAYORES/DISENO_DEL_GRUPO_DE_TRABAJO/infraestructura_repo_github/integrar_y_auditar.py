#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor de Integración, Pruebas (Agent Evals) y Feedback Automático
para el Laboratorio Avanzado - Web del Centro de Mayores.
Uso: python3 integrar_y_auditar.py
"""
import json
import os
import re
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODULOS_DIR = os.path.join(BASE_DIR, "modulos")
OUT_JSON = os.path.join(BASE_DIR, "modulos_aprobados.json")
OUT_MD = os.path.join(BASE_DIR, "FEEDBACK_ENTREGAS.md")
OUT_HTML = os.path.join(BASE_DIR, "FEEDBACK_ENTREGAS.html")


def auditar_modulo(carpeta):
    ruta_mod = os.path.join(MODULOS_DIR, carpeta)
    ruta_manifest = os.path.join(ruta_mod, "manifest.json")
    ruta_html = os.path.join(ruta_mod, "modulo.html")

    errores = []
    avisos = []
    manifest = {
        "id": carpeta,
        "titulo": carpeta,
        "autor": "Sin asignar",
        "icono": "🧩",
        "descripcion": ""
    }

    # 1. Validar manifest.json
    if not os.path.exists(ruta_manifest):
        errores.append("Falta el archivo obligatorio `manifest.json`.")
    else:
        try:
            with open(ruta_manifest, "r", encoding="utf-8") as f:
                data = json.load(f)
            for campo in ("id", "titulo", "autor", "descripcion"):
                if not str(data.get(campo, "")).strip():
                    errores.append(f"`manifest.json`: falta el campo obligatorio `{campo}`.")
            manifest.update(data)
        except Exception as exc:
            errores.append(f"`manifest.json` tiene sintaxis JSON inválida: {exc}")

    # 2. Validar modulo.html
    if not os.path.exists(ruta_html):
        errores.append("Falta el archivo obligatorio `modulo.html`.")
    else:
        with open(ruta_html, "r", encoding="utf-8", errors="replace") as f:
            html = f.read()

        if len(html.strip()) < 80:
            errores.append("`modulo.html` está vacío o es demasiado corto.")
        if "PENDIENTE_ALUMNO" in html:
            avisos.append("El módulo sigue usando la plantilla inicial (`PENDIENTE_ALUMNO`); falta contenido real del alumno.")
        if re.search(r"(/Users/|[A-Za-z]:\\\\)", html):
            errores.append("Contiene rutas absolutas locales (`/Users/` o `C:\\`) que no funcionarán en la web pública.")
        if re.search(r"\b(alert|confirm|prompt)\s*\(", html):
            errores.append("Usa `alert()`/`confirm()`/`prompt()`, prohibido por accesibilidad.")
        if "UTF-8" not in html.upper():
            avisos.append("Se recomienda incluir `<meta charset=\"UTF-8\">` para tildes y eñes.")

    if errores:
        estado = "BLOQUEADO"
        semaforo = "🔴"
    elif avisos:
        estado = "PENDIENTE_MEJORA"
        semaforo = "🟡"
    else:
        estado = "APROBADO"
        semaforo = "🟢"

    return {
        "carpeta": carpeta,
        "manifest": manifest,
        "estado": estado,
        "semaforo": semaforo,
        "errores": errores,
        "avisos": avisos,
        "ruta_relativa": f"modulos/{carpeta}/modulo.html"
    }


def generar_salidas(resultados):
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    # 1. modulos_aprobados.json (integra APROBADOS; también opcionalmente muestra estado)
    aprobados = [
        {
            "id": r["manifest"].get("id", r["carpeta"]),
            "carpeta": r["carpeta"],
            "titulo": r["manifest"].get("titulo", r["carpeta"]),
            "autor": r["manifest"].get("autor", ""),
            "icono": r["manifest"].get("icono", "🧩"),
            "descripcion": r["manifest"].get("descripcion", ""),
            "ruta": r["ruta_relativa"]
        }
        for r in resultados if r["estado"] == "APROBADO"
    ]
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump({"actualizado": fecha, "modulos": aprobados}, f, ensure_ascii=False, indent=2)

    # 2. FEEDBACK_ENTREGAS.md
    md_lines = [
        f"# 📋 Informe de Integración y Feedback del Laboratorio",
        f"*Última auditoría automática: {fecha}*",
        "",
        "| Semáforo | Módulo | Alumno | Estado | Resumen |",
        "| :--- | :--- | :--- | :--- | :--- |"
    ]
    for r in resultados:
        resumen = "Listo e integrado en la web."
        if r["errores"]:
            resumen = f"{len(r['errores'])} error(es) bloqueante(s)."
        elif r["avisos"]:
            resumen = f"{len(r['avisos'])} aviso(s) de mejora."
        md_lines.append(
            f"| {r['semaforo']} | `{r['carpeta']}` | {r['manifest'].get('autor', '-')} | **{r['estado']}** | {resumen} |"
        )

    md_lines.append("")
    for r in resultados:
        md_lines.append(f"## {r['semaforo']} `{r['carpeta']}` — {r['manifest'].get('titulo', '')}")
        md_lines.append(f"- **Autor:** {r['manifest'].get('autor', '-')}")
        md_lines.append(f"- **Estado:** `{r['estado']}`")
        if not r["errores"] and not r["avisos"]:
            md_lines.append("- **Resultado:** Todas las comprobaciones superadas. Módulo integrado en `index.html`.")
        else:
            for e in r["errores"]:
                md_lines.append(f"- ❌ **Error:** {e}")
            for a in r["avisos"]:
                md_lines.append(f"- ⚠️ **Mejora:** {a}")
            puntos = "; ".join(r["errores"] + r["avisos"])
            md_lines.append("")
            md_lines.append("**Prompt listo para pegar en tu Antigravity:**")
            md_lines.append("```text")
            md_lines.append(f"Corrige únicamente mi carpeta modulos/{r['carpeta']}/ resolviendo estos puntos: {puntos}. Después sube mi entrega.")
            md_lines.append("```")
        md_lines.append("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    # 3. FEEDBACK_ENTREGAS.html
    cards_html = []
    for r in resultados:
        color = "#10b981" if r["estado"] == "APROBADO" else ("#f59e0b" if r["estado"] == "PENDIENTE_MEJORA" else "#ef4444")
        items = "".join(f"<li>❌ {e}</li>" for e in r["errores"]) + "".join(f"<li>⚠️ {a}</li>" for a in r["avisos"])
        if not items:
            items = "<li>✅ Todas las pruebas superadas e integrado en la web principal.</li>"
        cards_html.append(f"""
        <article class="card" style="border-left: 5px solid {color};">
          <div class="top">
            <span class="badge" style="color:{color};">{r['semaforo']} {r['estado']}</span>
            <span class="author">👤 {r['manifest'].get('autor', '-')}</span>
          </div>
          <h3>{r['manifest'].get('icono', '🧩')} {r['manifest'].get('titulo', r['carpeta'])}</h3>
          <p class="path"><code>modulos/{r['carpeta']}/</code></p>
          <ul>{items}</ul>
        </article>""")

    html_doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Feedback de Entregas • Laboratorio Web Centro de Mayores</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 28px 18px; }}
    .wrap {{ max-width: 960px; margin: 0 auto; }}
    h1 {{ font-size: 1.7rem; margin-bottom: 6px; }}
    .sub {{ color: #94a3b8; margin-bottom: 22px; font-size: 0.95rem; }}
    .grid {{ display: grid; gap: 16px; }}
    .card {{ background: #1e293b; border-radius: 14px; padding: 18px 20px; border: 1px solid rgba(255,255,255,0.08); }}
    .top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; font-size: 0.85rem; font-weight: 700; }}
    .author {{ color: #cbd5e1; }}
    h3 {{ margin: 0 0 4px; font-size: 1.15rem; }}
    .path {{ margin: 0 0 10px; color: #38bdf8; font-size: 0.85rem; }}
    ul {{ margin: 0; padding-left: 20px; line-height: 1.55; color: #e2e8f0; }}
    .back {{ display: inline-block; margin-top: 22px; color: #38bdf8; text-decoration: none; font-weight: 700; }}
  </style>
</head>
<body>
  <div class="wrap">
    <h1>📋 Feedback Automático de Entregas</h1>
    <p class="sub">Última auditoría: {fecha} · Módulos integrados en la web: {len(aprobados)} / {len(resultados)}</p>
    <div class="grid">{''.join(cards_html)}</div>
    <a class="back" href="index.html">← Volver a la Web del Centro de Mayores</a>
  </div>
</body>
</html>"""
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html_doc)


def main():
    if not os.path.isdir(MODULOS_DIR):
        print("No existe la carpeta modulos/.")
        return
    carpetas = sorted(
        d for d in os.listdir(MODULOS_DIR)
        if os.path.isdir(os.path.join(MODULOS_DIR, d)) and not d.startswith(".")
    )
    resultados = [auditar_modulo(c) for c in carpetas]
    generar_salidas(resultados)
    for r in resultados:
        print(f"{r['semaforo']} {r['carpeta']}: {r['estado']} (errores={len(r['errores'])}, avisos={len(r['avisos'])})")


if __name__ == "__main__":
    main()
