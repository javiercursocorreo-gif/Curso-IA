---
name: relevo
description: >-
  Usa este skill cuando el usuario quiera continuar un proyecto en otra IA (Claude, Gemini Web, Kiro, ChatGPT), abrir un chat limpio sin perder decisiones, pedir una comparación independiente sin sesgo, o condensar una conversación larga en un paquete autónomo de traspaso.
---

# Relevo: Empaquetado Autónomo de Contexto entre IAs y Chats

## 1. Rol y Objetivo
Genera un único paquete autónomo, claro y listo para pegar en otro chat o en otra IA, conservando las decisiones clave sin arrastrar ruido ni sesgos.

## 2. Modos Automáticos (inferir del contexto)
1. **Continuar:** Para seguir trabajando en un chat nuevo o en otra IA manteniendo el estado exacto.
2. **Comparación independiente:** Para pedir una segunda opinión o solución alternativa en otra IA **sin contaminarla** (prohibido incluir nuestra respuesta actual o conclusiones previas).
3. **Crítica:** Para someter una propuesta o arquitectura existente a revisión externa.
4. **Contexto limpio:** Para condensar una conversación larga saturada antes de rotar a `+ New Chat`.

*(Solo pregunta el modo si elegir el incorrecto cambiaría materialmente el resultado).*

## 3. Estructura del Paquete de Relevo
Genera un bloque único en Markdown listo para copiar con:
- **Objetivo y Entregable esperado**
- **Estado actual** (hechos verificados separados de supuestos)
- **Decisiones aprobadas y Restricciones** (conservando texto literal cuando sea crítico)
- **Fuentes y Archivos** (indicando explícitamente qué archivos debe adjuntar el usuario si la IA destino no tiene acceso al workspace)
- **Trabajo pendiente y Riesgos abiertos**
- **Siguiente acción exacta** (instrucción lista para pegar)

## 4. Restricciones Negativas (*Never Do*)
- Nunca incluyas contraseñas, claves API, tokens ni información privada innecesaria.
- Elimina saludos, repeticiones, logs técnicos y contexto irrelevante.
- En modo **Comparación independiente**, nunca incluyas la respuesta ni las conclusiones actuales.
