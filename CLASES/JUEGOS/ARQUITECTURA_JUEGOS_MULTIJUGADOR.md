# 🏗️ ARQUITECTURA ESTÁNDAR DE JUEGOS INTERACTIVOS Y REMOTOS (`CURSO-IA/CLASES/JUEGOS/`)
*Versión: 2.0 | Actualizada: 25/12/2026 | Referencia probada: `1. AJEDREZ` y `2. DAMAS` (MQTT v5.10.1)*

> **Propósito:** Todo juego nuevo añadido a `CURSO-IA/CLASES/JUEGOS/` (del Juego 3 en adelante: Cuatro en Raya, Palabras Encadenadas, Veo Veo, Dominó, etc.) debe reutilizar **exactamente esta arquitectura probada**, evitando repetir errores de conexión, caché o usabilidad sénior.

---

## 1. Estructura Oficial de Cada Juego (Del Juego 2 en adelante)
*(Excepción: `1. AJEDREZ` se entrega como modelo de uso directo por su complejidad de motor).*

Cada carpeta `CURSO-IA/CLASES/JUEGOS/X. NOMBRE_JUEGO/` contiene:
1. **`MAPA_<JUEGO>.html`**:
   - Botón 1: **`📄 Ficha Guía & Prompt para crearlo tú mismo (PDF) ↗`** (Gemini Canvas en clase para 1 jugador + reto opcional en Antigravity para modo remoto).
   - Botón 2: **`🤖 Jugar contra la Máquina (BKP Oficial) ↗`** + botón **`📥 Descargar HTML (sin Classroom)`** (`download="..."`) para guardar el juego en el ordenador y jugarlo con doble clic sin depender de Classroom.
   - Botón 3 *(en juegos de 2 jugadores)*: **`🌐 Jugar en Remoto · 6 Mesas del Club (BKP Oficial) ↗`** + botón **`📥 Descargar HTML (sin Classroom)`** (`download="..."`).
   - **Cuadro informativo en el mapa (NO en el tablero):** «ℹ️ Reglas de las Partidas en Remoto (Tablas, Salir y Desconexiones)» explicando que si se corta internet o se cierra el navegador se avisa al rival, la mesa se libera y la partida en curso se pierde (pensado para sesiones en directo de 20–60 min, no varios días).
2. **`FICHA_PROMPT_<JUEGO>.pdf`**:
   - Paso 1 (En clase · Gemini Canvas): Prompt sin código para crear el juego **contra la Máquina** directamente en vista previa interactiva.
   - Paso 2 (Personalización y diálogo): 3 ideas para modificarlo con la IA (colores, dificultad, reglas o voz).
   - Paso 3 (En casa · Antigravity opcional): Cómo pedirle a Antigravity que construya la versión remota usando esta arquitectura.
3. **`<JUEGO>_CONTRA_MAQUINA.html`** y **`<JUEGO>_REMOTO_2_ALUMNOS.html`**.

---

## 2. Arquitectura Técnica Probada para Modo Remoto (6 Mesas del Club · MQTT v5.10.1)
Probada en Safari/Mac, Chrome/Windows, iPad y Android sin servidor propio ni registro (sustituye a la antigua PeerJS WebRTC que se bloqueaba en redes domésticas y móviles):

1. **Librería y Brokers WebSocket (`MQTT v5.10.1`):**
   - `<script src="https://unpkg.com/mqtt@5.10.1/dist/mqtt.min.js"></script>` con respaldo dinámico `https://cdn.jsdelivr.net/npm/mqtt@5.10.1/dist/mqtt.min.js`.
   - Broker principal: `wss://broker.emqx.io:8084/mqtt` + respaldo automático `wss://broker.hivemq.com:8884/mqtt`.
   - Indicador visual obligatorio de conexión (`Conectando...` / `Conectado` / `Sin conexión`) y botones de mesa deshabilitados hasta `mqttConnected === true`.
2. **6 Mesas Fijas por Juego (`cursoia_v2/<slug-juego>/mesa/1..6`):**
   - Cada juego usa su propio prefijo único (`cursoia_v2/ajedrez`, `cursoia_v2/damas`, `cursoia_v2/4enraya`, etc.) para no colisionar jamás entre juegos.
   - **Estado retenido (`retain: true`)** en `/mesa/<n>/state` para que cualquier jugador vea al instante las mesas verdes (`free`), amarillas (`waiting`) y rojas (`busy`).
   - **Mensajes de partida** en `/mesa/<n>/msg` con **deduplicación por `id` (`seenMsgs`)**, resolución determinista de colisión simultánea por `hostId` y `qos: 1` en jugadas.
   - **Resiliencia móvil (`iPad/Android`):** Heartbeat cada **4 s** con umbral de desconexión de **28 s**, ping inmediato en `visibilitychange`, refresco del anfitrión cada **10 s** (estados `> 35 s` se consideran obsoletos / mesa fantasma) y resincronización completa (`sync_req` / `sync_state` con `fen` y `ply`).
   - **Seguridad:** Impedir mover piezas antes de emparejarse (`if (!isPaired) return`), reiniciar el tablero al sentarse y al emparejarse, y aplicar `escapeHtml()` a todos los nombres y mensajes de chat (cero XSS).
3. **UX Sénior y Antidespistes (Obligatorios):**
   - **Banner verde destacado ARRIBA del tablero:** Explica en 2 pasos cómo mover (ej. *1) Toca tu pieza ➔ aparecen círculos verdes. 2) Pincha en el círculo verde que elijas*).
   - **Banner amarillo arriba de las mesas** cuando hay un compañero esperando: `🟡 <Nombre> está esperando en Mesa X — Pulsa aquí para jugar con él`.
   - **Aviso anti-mesas separadas:** Si el jugador pulsa una mesa libre habiendo alguien esperando en otra, `confirm(...)` le ofrece sentarse con él en 1 clic.
   - **Etiqueta personalizada en los botones de mesa:** Cada jugador ve su nombre primero (`🔴 Jugando: TuNombre vs Rival`).
   - **2.º jugador (fichas arriba):** Aviso visible + botón directo `🔄 Girar tablero` para tener sus fichas más cerca si quiere.
   - **Controles de partida en directo:** Chat de texto libre (`Enter` + botón `Enviar ➤`) + 3 saludos rápidos, botón **`🤝 Dejarlo en Tablas`** (con confirmación del rival), botón **`🔄 Jugar Revancha`** al terminar la partida, botón **`🚪 Acabar y Salir`** y liberación automática por timeout de heartbeat o `pagehide`.
   - **Prohibido en modo remoto:** Botones internos de WhatsApp (`wa.me` / `api.whatsapp.com`) y botón de voz/locución.
4. **Regla Anti-Bloqueo en Juegos de Tablero (Damas, etc.):**
   - Nunca bloquear el resto de piezas por capturas obligatorias silenciosas: mostrar siempre círculos verdes en cualquier pieza móvil y resaltar con **aro dorado** las piezas que tienen captura disponible.
