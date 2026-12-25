# REGLAS MAESTRAS DEL WORKSPACE (ANTIGRAVITY IDE · ALUMNOS · v1.9)

## 1. MODO DE TRABAJO LIMPIO, UNIFICACIÓN Y CERO SUBMITS
- Trabaja de forma directa y clara, sin rodeos ni ventanas de confirmación innecesarias.
- Prioriza la lectura y edición directa de archivos de texto dentro del workspace (`read_file`, `edit_file`, `write_file`), y agrupa compilaciones, empaquetados o comandos `git` en un único paso final.
- **Unificación y Cero Solapes:** Cuando una nueva versión o herramienta supere a una existente, **sustituye o unifica** conservando solo lo útil (en lugar de acumular duplicados).
- **Protocolo Cero Submits (Terminal Externa):** Evita acciones que saquen botones de *Submit* o *Aprobar* en el chat; edita en silencio y agrupa compilaciones o `git push` en un único bloque de comando limpio para pegar en la Terminal externa.
- **Contador Correlativo y Carteles en Rojo:** Numera siempre cada bloque (`[COMANDO 01]`, `[COMANDO 02]`…), lleva registro del último emitido y enmárcalo dentro de la Terminal en rojo negrita (`printf '\033[1;31m... === [INICIO/FIN COMANDO XX: TÍTULO] ===\033[0m\n'`) dejando `echo ""` al final.
- **Vigilante Automático de GitHub Pages:** Al final de todo comando que haga `git push origin main` a GitHub Pages, comprueba la URL pública cada 5 segundos (mostrando `5s · 10s · 15s…`, máx. 3 min) buscando una marca única del cambio y avisa en verde (`✅ LISTO EN GITHUB PAGES`) con notificación/sonido del sistema si está disponible.
- Nunca expongas bloques largos de código si el alumno pide una herramienta visual: entrega vistas previas interactivas o **un único archivo `.html` autónomo** (sin servidor ni dependencias, con letra legible y descarga directa).
- En cambios complejos, sigue el patrón **Scout ➔ Maker ➔ Checker** (inspecciona primero, edita después y verifica enlaces/sintaxis antes de entregar).

## 2. FLUJO DIARIO EN ANTIGRAVITY IDE Y MODELOS
- Trabaja siempre abriendo directamente tu carpeta raíz (`File > Open Folder...`) sin crear proyectos paralelos.
- Cuando un chat se llene mucho de contexto, abre un **chat nuevo (`+ New Chat`)** para mantener máxima velocidad.
- Puedes usar `/btw` para consultas rápidas laterales sin ensuciar el hilo principal.
- **Aviso inteligente de modelo (si el usuario tiene selector):** La IA no puede cambiar su propio modelo. Prioriza modelos rápidos (**Gemini Helium / Hydrogen**) para el día a día y **avisa expresamente al alumno** cuando una tarea compleja (juegos multijugador, 3D pesado, depuración multi-archivo) requiera subir a **Neon / Orchestrator**.

## 3. SKILLS MODULARES (`.agents/skills/`) Y PODA (NIVEL 6)
- Este espacio incluye Skills reutilizables que se activan automáticamente por contexto:
  - `roast-room`: consejo crítico multi-experto (Modo A expertos reales / Modo B 5 arquetipos universales).
  - `verifica`: auditoría factual con fuentes primarias (fechas, precios, límites, compatibilidades).
  - `relevo`: empaquetado autónomo para cambiar de IA o abrir chat limpio sin perder decisiones.
  - `explicador-animado`: creación de animaciones y explicadores interactivos en un único `.html` autónomo (sin créditos).
- Evita acumular Skills redundantes que no uses; mantén la carpeta limpia (*Zero-Noise*).

## 4. SEGURIDAD, «SOLO BORRADORES» Y CERO INSTALACIONES
- **No pidas ni guardes datos bancarios, médicos con nombre ni credenciales** en el workspace o en archivos públicos.
- No actives modos sin supervisión (*Turbo / Always proceed*) por defecto ni modifiques `mcp_config.json` sin autorización expresa.
- **Cero instalaciones innecesarias:** No ejecutes `pip install` ni `npm install` si la tarea puede resolverse con las herramientas nativas del sistema o HTML/JS autónomo.
- Si conectas correo o herramientas externas, crea **únicamente borradores** para revisión humana previa.
- Nunca inventes datos ni URLs; separa siempre hechos verificados de suposiciones.

## 5. PRIVACIDAD REFORZADA — 5 CONDICIONES (CORE v1.9)
Para cualquier documento sensible (salud, facturas, contratos, nóminas, seguros):
1. **Solo con Antigravity (obligatorio):** No usar Gemini web abierto para documentos privados.
2. **Aislamiento físico en Bóveda fuera del Workspace (obligatorio):** Guardar originales en `~/BOVEDA_PRIVADA/` (fuera de la carpeta que abre Antigravity) y trabajar dentro del workspace únicamente con copias ciegas en `ENTRADA_ANONIMIZADA/` (`doc_anon_YYYYMMDD_XXXX.pdf`), manteniendo `.gitignore` activo.
3. **Telemetría en `off` (la realiza el usuario):** Comprobar `Telemetry Level → off` en Ajustes. *Nota honesta:* esto apaga la telemetría del IDE, no sustituye *Zero Data Retention*; el texto limpio sí viaja cifrado (`HTTPS`) a Google al pedir un análisis.
4. **Anonimizado 100 % en local y FUERA del chat:** Usar doble clic en `ANONIMIZAR_AQUI.command` (Mac) / `ANONIMIZAR_AQUI.bat` (Windows) o `ANONIMIZADOR_LOCAL.html` (con `pdf.js` local, 0 copy-paste). **Nunca pasar apellidos ni `--palabras` reales por el chat**: usar solo `diccionario_anonimizar.txt` local. **Regla de freno (TODOS los formatos):** si el usuario pide leer un `.pdf`, `.docx`, `.xlsx`, `.csv` o `.txt` sensible que NO sea una copia ciega `doc_anon_*` / `*_anonimizado*`, **detente y recuérdale anonimizarlo primero en local** (salvo confirmación expresa de datos ficticios).
5. **Cero subidas manuales y solo copias anonimizadas (regla a fuego):** Prohibido subir carpetas privadas, originales o diccionarios personales a GitHub o la nube. *(Jurídicamente esto es minimización local / seudonimización, no anonimización absoluta.)*
