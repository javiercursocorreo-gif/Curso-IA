# PROMPT 2 — Informe Detallado de las Fuentes en NotebookLM (Auditoría del Core)

**Uso:** Una vez importadas las fuentes del Deep Research en **NotebookLM**, pegar este prompt en el chat o en Studio para generar el informe técnico accionable y compararlo después con nuestro Core de Antigravity y Kiro.

```text
Analiza todas las fuentes recopiladas y genera un informe técnico estructurado, accionable y sin relleno con el siguiente formato exacto:

1. **Catálogo de Técnicas y Casos de Uso Avanzados (numerados):**
   Para cada técnica o patrón encontrado en las fuentes, indica en formato ficha breve:
   - **Nombre de la técnica / caso de uso**
   - **Problema real que resuelve** (ej. pérdida de contexto, alucinaciones, gasto de tokens, ediciones rotas, lentitud).
   - **Cómo se implementa paso a paso** (archivos, reglas, hooks, comandos, estructura de prompts o flujo de trabajo).
   - **Métrica o beneficio demostrado** según las fuentes.
   - **Fuente exacta** que lo respalda.

2. **Patrones de Fallo y Anti-Patrones Detectados:**
   Lista qué prácticas aparentemente buenas empeoran en realidad el rendimiento del agente según las fuentes y por qué.

3. **Checklist de Madurez Agéntica (Top 10 Acciones de Mayor Impacto):**
   Ordena de mayor a menor impacto las 10 mejoras concretas que un sistema con instrucciones modulares, subagentes, hooks, specs y control de versiones debería auditar para subir al siguiente nivel.

No inventes nada fuera de las fuentes ni resumas en generalidades abstractas: necesito mecanismos concretos, nombres reales de patrones y pasos aplicables directamente.
```
