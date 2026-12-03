# REGLAS DEL LABORATORIO (ANTIGRAVITY IDE)

## 1. Para los Alumnos (Propiedad Exclusiva de Carpeta)
- **Aislamiento estricto:** Cada alumno trabaja **exclusivamente** dentro de su carpeta asignada en `modulos/<su_carpeta>/` (`manifest.json` y `modulo.html`).
- **Prohibido editar** `index.html`, `modulos_aprobados.json`, `integrar_y_auditar.py` ni carpetas de otros compañeros.
- **Diseño accesible (+65):** Letra grande y legible (mínimo 16 px), alto contraste, sin `alert()`/`confirm()`, y sin rutas locales (`/Users/...` o `C:\`).
- **Entrega en 1 frase:** Cuando el alumno diga *«Sube mi módulo al laboratorio»*, ejecuta `python3 entregar_modulo.py --modulo <su_carpeta>` sin pedir confirmaciones intermedias.

## 2. Para el Profesor (Comando de Integración)
- Cuando el profesor diga *«Integra las entregas del laboratorio»*:
  1. Ejecuta `git pull origin main`.
  2. Ejecuta `python3 integrar_y_auditar.py`.
  3. Muestra el resumen por alumno (`🟢 APROBADO`, `🟡 PENDIENTE_MEJORA`, `🔴 BLOQUEADO`).
  4. Sube `modulos_aprobados.json`, `FEEDBACK_ENTREGAS.md` y `FEEDBACK_ENTREGAS.html` con `git push origin main`.
