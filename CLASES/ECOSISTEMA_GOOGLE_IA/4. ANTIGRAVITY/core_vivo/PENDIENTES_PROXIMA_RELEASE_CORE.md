# 📦 PENDIENTES PARA LA PRÓXIMA RELEASE DEL CORE (`MI_ESPACIO_ANTIGRAVITY.zip`)

*Última release publicada del ZIP: `23/12/2026` (`v1.6`)*  
*Función de este documento: acumular mejoras reales e invisibles del Core antes de empaquetar una nueva versión del ZIP y del actualizador (`actualizar_core_antigravity.py`), para no forzar descargas por cambios mínimos y no olvidar nada.*

---

## 🎯 Criterio de Entrada (Qué va al Core vs. qué va a las Guías PDF)
- **SÍ entra en el Core (`core_vivo/AGENTS.md` / `.agents/skills/`):** reglas invisibles que mejoran cómo trabaja la IA para **todos** los alumnos (gratis o Pro).
- **NO entra en el Core (va en las Guías PDF):** acciones manuales del usuario (desmarcar *Telemetry* en Settings, pulsar *View Usage*, elegir `Gemini Helium` en el desplegable — no disponible en plan gratis).

---

## 📝 Cambios Pendientes para Próxima Release (`v1.7`)
- *(Sin pendientes acumulados tras la release `v1.6` del 23/12/2026.)*

---

## ✅ Liberado en `v1.6` (`23/12/2026`)
- [x] **Regla de Unificación y Cero Solapes** en `AGENTS.md` / `GEMINI.md`.
- [x] **Aviso Inteligente de Modelo (`Helium / Hydrogen` vs. `Neon / Orchestrator`)** recordando que la IA no cambia su propio modelo.
- [x] **Prioridad Cero Submits en Edición Directa** (`read_file` / `edit_file` / `write_file`).
- [x] **Cero instalaciones innecesarias** (*Dependency Rabbit Hole*) y **privacidad/seguridad local básica** (sin datos bancarios/médicos ni *Turbo* por defecto ni tocar `mcp_config.json`).
- [x] **Carpeta limpia (*Zero-Noise*)**, **HTML autónomo** y nueva Skill **`explicador-animado`**.
- [x] **Corrección de `BASE_URL`** en `actualizar_core_antigravity.py` apuntando a `ECOSISTEMA_GOOGLE_IA/4.%20ANTIGRAVITY/core_vivo`.
- [x] **Estado Corporativo:** `GitHub Copilot` descartado; línea corporativa exclusivamente **Antigravity Empresa** (con futura migración prevista a **Kiro / Kilo**).

---

## 🧭 Cambios Solo para Guías PDF (NO obligan a actualizar el ZIP)
- [ ] Verificar mención de **`Gemini Helium`** dentro de `GUIA_ANTIGRAVITY_3_0_NOVEDADES.pdf` (`#2` de Antigravity; ya visible en la tarjeta web).

---

## ✅ Checklist al Publicar la Próxima Release
1. Pasar los puntos aprobados de arriba a `core_vivo/AGENTS.md` (y Skills si aplica).
2. Regenerar `MI_ESPACIO_ANTIGRAVITY.zip` con el contenido actualizado de `core_vivo/`.
3. Actualizar la fecha del botón de descarga en `MAPA_ECOSISTEMA_ANTIGRAVITY.html` y `MAPA_LO_BASICO.html` (`?v=YYYYMMDD`).
4. Vaciar/archivar los puntos aplicados en este archivo y anotar la nueva fecha de release arriba.
5. Hacer `git add`, `git commit` y `git push origin main` en `CURSO-IA`.

- **[25/12/2026 · Para Core v1.8 — Alumnos y Empresa]** Incorporar **`anonimizar_pdf_local.py`** dentro de `core_vivo/` (extracción nativa `PDFKit` en macOS + `pdftotext` + fallback `zlib`, normalización NFC, etiquetas médicas/fiscales españolas, segunda pasada automática para cabeceras/pies y fechas `DD/Mes/AAAA` < 2010), sustituyendo la limitación actual de `anonimizar_documentos.py` (que solo cubre `.docx/.txt/.md/.csv`). Recopilar **únicamente nombres de etiquetas faltantes** reportadas por los alumnos (nunca sus PDFs).
