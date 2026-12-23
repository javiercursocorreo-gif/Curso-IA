---
name: explicador-animado
description: Usa este skill cuando el alumno pida crear una animación o explicación interactiva paso a paso ("cómo funciona por dentro", diagrama animado o historia visual) en un archivo HTML autónomo sin gastar créditos de vídeo.
---

# Explicador Animado HTML (Sin Créditos)

## Objetivo
Entregar **un único archivo `.html` autónomo** (sin servidor, sin librerías externas obligatorias, sin instalaciones) que explique un proceso, aparato, idea o historia de forma visual, clara y animada con doble clic.

## Reglas de Diseño
1. **Todo en 1 archivo `.html`:** CSS y JavaScript integrados; si usas gráficos, prioriza SVG limpio o HTML5 Canvas.
2. **Legibilidad y ergonomía:**
   - Alto contraste, tipografía grande y botones amplios táctiles (`Anterior`, `Siguiente`, `Reproducir / Pausar`, `Reiniciar`).
   - Explicaciones cortas de 1–2 frases por paso (sin muros de texto).
3. **Control paso a paso:**
   - Barra de progreso visible (`Paso 1 de N`) y navegación por clic o flechas del teclado.
   - Animación suave que se pausa/reanuda limpiamente.
4. **Cero fricción para el alumno:**
   - No muestres el código fuente completo en el chat salvo que el alumno lo pida expresamente.
   - Indica únicamente la ruta del `.html` creado para abrirlo con doble clic en Chrome, Safari o Edge.
   - Verifica antes de entregar que no hay errores de sintaxis JS ni textos cortados.
