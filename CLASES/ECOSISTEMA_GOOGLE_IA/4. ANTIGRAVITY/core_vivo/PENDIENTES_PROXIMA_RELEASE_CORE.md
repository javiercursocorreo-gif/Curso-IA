# 📦 PENDIENTES PARA LA PRÓXIMA RELEASE DEL CORE (`MI_ESPACIO_ANTIGRAVITY.zip`)

*Última release publicada del ZIP: `13/12/2026`*  
*Función de este documento: acumular mejoras reales e invisibles del Core antes de empaquetar una nueva versión del ZIP y del actualizador (`actualizar_core_antigravity.py`), para no forzar descargas por cambios mínimos y no olvidar nada.*

---

## 🎯 Criterio de Entrada (Qué va al Core vs. qué va a las Guías PDF)
- **SÍ entra en el Core (`core_vivo/AGENTS.md` / `.agents/skills/`):** reglas invisibles que mejoran cómo trabaja la IA para **todos** los alumnos (gratis o Pro).
- **NO entra en el Core (va en las Guías PDF):** acciones manuales del usuario (desmarcar *Telemetry* en Settings, pulsar *View Usage*, elegir `Gemini Helium` en el desplegable — no disponible en plan gratis).

---

## 📝 Cambios Pendientes de Incorporar en la Próxima Release

- [ ] **Regla de Unificación y Cero Solapes:** Cuando salga una nueva versión o herramienta que supere a una existente en el curso o en los mapas, **sustituir/unificar** conservando únicamente lo útil de la antigua (en lugar de acumular tarjetas o documentos duplicados).
- [ ] **Aviso Inteligente de Modelo (solo si el usuario tiene selector):** Recordar al agente que no puede cambiar su propio modelo y que debe avisar expresamente cuando una tarea compleja requiera subir a un modelo superior (`Orchestrator` / `Neon`), dejando los modelos rápidos (`Helium` / `Hydrogen`) para el día a día.
- [ ] **Prioridad Cero Submits en Edición Directa:** Realizar lecturas y ediciones de texto con `read_file` / `edit_file` / `write_file` dentro del workspace, y agrupar compilaciones, copias y `git` en un único bloque `[COMANDO XX]` final.
- [ ] **Estado Corporativo (Referencia Interna):** `GitHub Copilot` queda descartado definitivamente para empresa; la línea corporativa es exclusivamente **Antigravity Empresa** (con futura migración prevista a **Kiro / Kilo**).

---

## 🧭 Cambios Solo para Guías PDF (NO obligan a actualizar el ZIP)
- [ ] Añadir 1 línea informativa sobre **`Gemini Helium`** (relevo de `Hydrogen` como modelo rápido) en `GUIA_ANTIGRAVITY_3_0_NOVEDADES.pdf` (`#6` de Antigravity).

---

## ✅ Checklist al Publicar la Próxima Release
1. Pasar los puntos aprobados de arriba a `core_vivo/AGENTS.md` (y Skills si aplica).
2. Regenerar `MI_ESPACIO_ANTIGRAVITY.zip` con el contenido actualizado de `core_vivo/`.
3. Actualizar la fecha del botón de descarga en `MAPA_ECOSISTEMA_ANTIGRAVITY.html` (`?v=YYYYMMDD`).
4. Vaciar/archivar los puntos aplicados en este archivo y anotar la nueva fecha de release arriba.
5. Hacer `git add`, `git commit` y `git push origin main` en `CURSO-IA`.
