# REGLAS MAESTRAS DEL WORKSPACE (ANTIGRAVITY IDE · ALUMNOS)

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
