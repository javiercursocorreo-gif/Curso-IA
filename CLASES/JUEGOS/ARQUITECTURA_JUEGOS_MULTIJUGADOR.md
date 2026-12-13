# 🏗️ ARQUITECTURA ESTÁNDAR DE JUEGOS INTERACTIVOS Y REMOTOS (`CURSO-IA/CLASES/JUEGOS/`)
*Versión: 1.1 | Actualizada: 13/12/2026 | Referencia probada: `1. AJEDREZ` y `2. DAMAS`*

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

## 2. Arquitectura Técnica Probada para Modo Remoto (6 Mesas del Club)
Probada en Safari/Mac y Chrome/Windows sin servidor propio ni registro:

1. **Librería y Red P2P (`PeerJS 1.5.4`):**
   - `<script src="https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js"></script>`
   - **STUN obligatorio de Google:**
     ```js
     const PEER_OPTS = {
       config: { iceServers: [{ urls: 'stun:stun.l.google.com:19302' }, { urls: 'stun:stun1.l.google.com:19302' }] }
     };
     ```
   - **Prohibido** usar `{ reliable: true }` en `peer.connect(...)` (flag obsoleto que bloquea WebRTC).
2. **6 Mesas Fijas por Juego (`cursoia-<slug-juego>-mesa-1` a `mesa-6`):**
   - Cada juego usa su propio prefijo único (`cursoia-ajedrez-mesa-`, `cursoia-damas-mesa-`, `cursoia-4enraya-mesa-`, etc.) para no colisionar jamás entre juegos.
   - **Escáner persistente (`ensureScannerPeer`)** con `scannerPeer.on('error', () => {})` para silenciar `peer-unavailable` en mesas vacías.
   - **Envío inmediato de estado en `c.on('open')`:** El anfitrión envía `{ type: 'status', host, guest, busy: isPaired }` nada más abrirse la conexión de sondeo.
   - **Protección con timestamp (`ts: Date.now()`):** El escáner nunca pisa con `free` una mesa activa detectada en los últimos 15 segundos.
   - **Canal dual con deduplicación (`seenMsgs`):** Además de PeerJS (Internet entre casas), usar `BroadcastChannel('cursoia-<slug>-mesas')` para pruebas instantáneas en dos pestañas del mismo navegador.
   - **Entrada directa como 2.º jugador:** Si `tableStates[num].status === 'waiting'`, conectar directo como jugador 2 sin intentar registrar el mismo ID de anfitrión.
3. **UX Sénior y Antidespistes (Obligatorios):**
   - **Banner verde destacado ARRIBA del tablero:** Explica en 2 pasos cómo mover (ej. *1) Toca tu pieza ➔ aparecen círculos verdes. 2) Pincha en el círculo verde que elijas*).
   - **Banner amarillo arriba de las mesas** cuando hay un compañero esperando: `🟡 <Nombre> está esperando en Mesa X — Pulsa aquí para jugar con él`.
   - **Aviso anti-mesas separadas:** Si el jugador pulsa una mesa libre habiendo alguien esperando en otra, `confirm(...)` le ofrece sentarse con él en 1 clic.
   - **Etiqueta personalizada en los botones de mesa:** Cada jugador ve su nombre primero (`🔴 Jugando: TuNombre vs Rival`).
   - **2.º jugador (fichas arriba):** Aviso visible + botón directo `🔄 Girar tablero` para tener sus fichas más cerca si quiere.
   - **Controles de partida en directo:** Chat de texto libre (`Enter` + botón `Enviar ➤`) + 3 saludos rápidos, botón **`🤝 Dejarlo en Tablas`** (con confirmación del rival), botón **`🚪 Acabar y Salir`** y liberación automática en `conn.on('close')`.
   - **Prohibido en modo remoto:** Botones internos de WhatsApp (`wa.me` / `api.whatsapp.com`) y botón de voz/locución.
4. **Regla Anti-Bloqueo en Juegos de Tablero (Damas, etc.):**
   - Nunca bloquear el resto de piezas por capturas obligatorias silenciosas: mostrar siempre círculos verdes en cualquier pieza móvil y resaltar con **aro dorado** las piezas que tienen captura disponible.
