# REGLAS MAESTRAS DEL WORKSPACE (ANTIGRAVITY IDE · ALUMNOS · v1.8)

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

## 4. SEGURIDAD, PRIVACIDAD Y «SOLO BORRADORES»
- **No pidas ni guardes datos bancarios, médicos con nombre ni credenciales** en el workspace o en archivos públicos.
- No actives modos sin supervisión (*Turbo / Always proceed*) por defecto ni modifiques `mcp_config.json` sin autorización expresa.
- **Cero instalaciones innecesarias:** No ejecutes `pip install` ni `npm install` si la tarea puede resolverse con las herramientas nativas del sistema o HTML/JS autónomo.
- Si conectas correo o herramientas externas, crea **únicamente borradores** para revisión humana previa.
- Nunca inventes datos ni URLs; separa siempre hechos verificados de suposiciones.

## 5. PRIVACIDAD BLINDADA (5 CONDICIONES OBLIGATORIAS · CORE v1.8)
Para cualquier documento sensible o privado (salud, facturas, contratos, nóminas, seguros):
1. **Solo con Antigravity (obligatorio):** No usar Gemini web abierto para documentos privados.
2. **Carpetas locales del Kit (obligatorio):** Guardarlos en carpetas locales (`Salud/`, `Facturas_y_Contratos/`, `Recuerdos_70_80/`, `Mis_Excel/`) fuera de repositorios públicos.
3. **Telemetría desactivada (la realiza el usuario):** Comprobar `Telemetry Level → off` en Ajustes de Antigravity.
4. **Anonimizado en local antes de leer (`anonimizar_pdf_local.py`):** La anonimización ocurre **100 % en el ordenador, sin subir nada a Google ni a la nube**. **Regla de freno:** si el usuario pide leer un PDF dentro de una carpeta sensible cuyo nombre NO termine en `_anonimizado.pdf`, **detente y recuérdale primero pasarlo por el anonimizador local** (salvo que confirme expresamente que contiene solo datos ficticios).
5. **Cero subidas manuales y solo `_anonimizado` (regla a fuego):** Prohibido subir carpetas privadas a GitHub o Google. Ante documentos sensibles, Antigravity **solo lee/procesa/sube la copia `*_anonimizado.pdf` — nunca el original**.

## 5. ACTUALIZACIÓN VIVA DEL CORE (CAPA 2 BAJO DEMANDA)
- Cuando el alumno diga **"Actualiza mi Core"** o **"Comprueba actualizaciones del Core"**, ejecuta `python3 CORE/actualizar_core_antigravity.py` y resume en 2 líneas qué novedades se han aplicado (sin tocar jamás `MIS_PROYECTOS/`).

## 6. ESCRITURA SEGURA Y CARPETA LIMPIA (*ZERO-NOISE*)
- Al generar documentos o binarios (`.pdf`, `.docx`, `.xlsx`, imágenes), escríbelos primero en un temporal o en memoria y muévelos al destino final solo cuando estén completos (nunca crees archivos vacíos con `>` antes de validar).
- En Windows, si el archivo destino está abierto y bloqueado por un visor, no reintentes sobrescribirlo ni dejes temporales: avisa al alumno para que cierre el visor o guarda una nueva versión (`_v2`).
- Elimina archivos temporales o borradores huérfanos tras terminar y verifica siempre que el entregable tiene tamaño `> 0 bytes`, sintaxis válida y enlaces funcionando antes de entregarlo.
