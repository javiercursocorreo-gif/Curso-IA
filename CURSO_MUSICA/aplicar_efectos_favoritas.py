#!/usr/bin/env python3
"""Aplica los efectos MIDI combinables (cada tipo en una línea) y solo Reverb 100/127 a las 15 canciones favoritas."""
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FAVORITAS = [
    "CANCION_01_TO_ALL_THE_GIRLS.html",
    "CANCION_02_HALLELUJAH.html",
    "CANCION_04_CUANDO_CALIENTA_EL_SOL.html",
    "CANCION_05_CON_TE_PARTIRO.html",
    "CANCION_09_AMOR_AMOR_AMOR.html",
    "CANCION_16_MY_HEART_WILL_GO_ON.html",
    "CANCION_19_PERFIDIA.html",
    "CANCION_21_AMAPOLA.html",
    "CANCION_25_CANT_HELP_FALLING_IN_LOVE.html",
    "CANCION_26_UNCHAINED_MELODY.html",
    "CANCION_29_BORN_FREE.html",
    "CANCION_34_WHAT_A_WONDERFUL_WORLD.html",
    "CANCION_36_O_SOLE_MIO.html",
    "CANCION_37_PARLAMI_DAMORE_MARIU.html",
    "CANCION_38_YOULL_BE_IN_MY_HEART.html",
]

FX_HTML_BLOCK = """            <!-- LÍNEA 3: REVERB (SOLO 100 Y 127) -->
            <div class="hud-fx-row-group" style="display:flex; flex-direction:column; align-items:center; gap:4px; width:100%;">
                <div style="display:flex; align-items:center; gap:6px; justify-content:center; width:100%; flex-wrap:wrap;">
                    <span style="color:#a78bfa; font-weight:800; font-size:0.74rem; min-width:64px; text-align:right;">REVERB:</span>
                    <button class="hud-reverb-btn active-reverb" data-reverb="100" onclick="cambiarReverb(100, this)" style="background:linear-gradient(180deg, #7c3aed 0%, #5b21b6 100%); color:#ffffff; border:1px solid #a78bfa; padding:4px 10px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;" title="Reverb catedral intenso (CC91 = 100)">⛪ Rev 100</button>
                    <button class="hud-reverb-btn" data-reverb="127" onclick="cambiarReverb(127, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 10px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;" title="Reverb máximo envolvente (CC91 = 127)">🌌 Rev 127</button>
                </div>
                <!-- LÍNEA 4: CHORUS (CC93) -->
                <div style="display:flex; align-items:center; gap:6px; justify-content:center; width:100%; flex-wrap:wrap;">
                    <span style="color:#34d399; font-weight:800; font-size:0.74rem; min-width:64px; text-align:right;">CHORUS:</span>
                    <button class="hud-fx-btn active-fx" data-fx="chorus" data-val="0" onclick="aplicarEfectoMidi('chorus', 0x5D, 0, this)" style="background:#059669; color:#fff; border:1px solid #34d399; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Off</button>
                    <button class="hud-fx-btn" data-fx="chorus" data-val="35" onclick="aplicarEfectoMidi('chorus', 0x5D, 35, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Suave 35</button>
                    <button class="hud-fx-btn" data-fx="chorus" data-val="80" onclick="aplicarEfectoMidi('chorus', 0x5D, 80, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Rico 80</button>
                </div>
                <!-- LÍNEA 5: TONO / BRILLO (CC74) -->
                <div style="display:flex; align-items:center; gap:6px; justify-content:center; width:100%; flex-wrap:wrap;">
                    <span style="color:#fbbf24; font-weight:800; font-size:0.74rem; min-width:64px; text-align:right;">TONO:</span>
                    <button class="hud-fx-btn" data-fx="tono" data-val="48" onclick="aplicarEfectoMidi('tono', 0x4A, 48, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Cálido 48</button>
                    <button class="hud-fx-btn active-fx" data-fx="tono" data-val="64" onclick="aplicarEfectoMidi('tono', 0x4A, 64, this)" style="background:#d97706; color:#fff; border:1px solid #fbbf24; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Normal 64</button>
                    <button class="hud-fx-btn" data-fx="tono" data-val="88" onclick="aplicarEfectoMidi('tono', 0x4A, 88, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Brillo 88</button>
                </div>
                <!-- LÍNEA 6: COLA / RELEASE (CC72) -->
                <div style="display:flex; align-items:center; gap:6px; justify-content:center; width:100%; flex-wrap:wrap;">
                    <span style="color:#38bdf8; font-weight:800; font-size:0.74rem; min-width:64px; text-align:right;">COLA:</span>
                    <button class="hud-fx-btn active-fx" data-fx="cola" data-val="64" onclick="aplicarEfectoMidi('cola', 0x48, 64, this)" style="background:#0284c7; color:#fff; border:1px solid #38bdf8; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Normal</button>
                    <button class="hud-fx-btn" data-fx="cola" data-val="85" onclick="aplicarEfectoMidi('cola', 0x48, 85, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Larga 85</button>
                </div>
                <!-- LÍNEA 7: VIBRATO (CC01) + RESET -->
                <div style="display:flex; align-items:center; gap:6px; justify-content:center; width:100%; flex-wrap:wrap;">
                    <span style="color:#f472b6; font-weight:800; font-size:0.74rem; min-width:64px; text-align:right;">VIBRATO:</span>
                    <button class="hud-fx-btn active-fx" data-fx="vib" data-val="0" onclick="aplicarEfectoMidi('vib', 0x01, 0, this)" style="background:#db2777; color:#fff; border:1px solid #f472b6; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Off</button>
                    <button class="hud-fx-btn" data-fx="vib" data-val="32" onclick="aplicarEfectoMidi('vib', 0x01, 32, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto;">Suave 32</button>
                    <button onclick="resetEfectosMidi(this)" style="background:#334155; color:#f8fafc; border:1px solid #64748b; padding:4px 9px; min-height:28px; border-radius:6px; font-weight:800; font-size:0.74rem; cursor:pointer; touch-action:manipulation; pointer-events:auto; margin-left:6px;" title="Restaurar todos los efectos">🔄 Reset FX</button>
                </div>
            </div>"""

FX_JS_BLOCK = """    const FX_COLORS = {
        chorus: { bg: '#059669', border: '#34d399' },
        tono:   { bg: '#d97706', border: '#fbbf24' },
        cola:   { bg: '#0284c7', border: '#38bdf8' },
        vib:    { bg: '#db2777', border: '#f472b6' }
    };

    async function aplicarEfectoMidi(tipo, ccHex, valor, btn = null) {
        if (btn && typeof dispararDestelloBoton === 'function') dispararDestelloBoton(btn);
        const col = FX_COLORS[tipo] || { bg: '#059669', border: '#34d399' };
        document.querySelectorAll(`.hud-fx-btn[data-fx="${tipo}"]`).forEach(b => {
            b.classList.remove('active-fx');
            b.style.background = '#1e293b';
            b.style.color = '#cbd5e1';
            b.style.borderColor = '#475569';
            if (parseInt(b.getAttribute('data-val'), 10) === valor) {
                b.classList.add('active-fx');
                b.style.background = col.bg;
                b.style.color = '#ffffff';
                b.style.borderColor = col.border;
            }
        });
        if (!midiOutput && (!midiAccessInstance || (typeof obtenerSalidasDisponibles === 'function' && obtenerSalidasDisponibles().length === 0))) {
            if (typeof conectarMIDI === 'function') await conectarMIDI();
        }
        try {
            [0, 1, 2, 3, 15].forEach(ch => {
                enviarMidiGlobal([0xB0 | ch, ccHex, valor]);
            });
            const log = document.getElementById('log-midi');
            if (log) log.innerHTML = `🎛️ ${tipo.toUpperCase()} ajustado a <b>CC${ccHex} = ${valor}</b>.`;
        } catch(e) {
            console.error('Error aplicando efecto MIDI:', e);
        }
    }

    async function resetEfectosMidi(btn = null) {
        if (btn && typeof dispararDestelloBoton === 'function') dispararDestelloBoton(btn);
        await cambiarReverb(100);
        await aplicarEfectoMidi('chorus', 0x5D, 0);
        await aplicarEfectoMidi('tono', 0x4A, 64);
        await aplicarEfectoMidi('cola', 0x48, 64);
        await aplicarEfectoMidi('vib', 0x01, 0);
    }
"""


def actualizar_cancion(fname):
    path = os.path.join(BASE_DIR, fname)
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read()

    # 1. Reemplazar bloque antiguo de Reverb (+ posible bloque FX de C34) hasta el cierre del HUD
    pat_c34 = re.compile(
        r"<!-- LÍNEA 3: 5 GRADOS DE REVERB EN DIRECTO \(CC91\) -->.*?<!-- LÍNEA 4: LABORATORIO DE EFECTOS MIDI COMBINABLES.*?</div>\s*(?=</div>\s*<!-- CONTENEDOR)",
        re.DOTALL
    )
    pat_reverb = re.compile(
        r"<!-- LÍNEA 3: 5 GRADOS DE REVERB EN DIRECTO \(CC91\) -->.*?</div>",
        re.DOTALL
    )
    pat_fx_existing = re.compile(
        r"<!-- LÍNEA 3: REVERB \(SOLO 100 Y 127\) -->.*?</div>\s*</div>",
        re.DOTALL
    )

    if pat_fx_existing.search(txt):
        txt = pat_fx_existing.sub(FX_HTML_BLOCK, txt, count=1)
    elif pat_c34.search(txt):
        txt = pat_c34.sub(FX_HTML_BLOCK + "\n", txt, count=1)
    elif pat_reverb.search(txt):
        txt = pat_reverb.sub(FX_HTML_BLOCK, txt, count=1)
    else:
        print(f"[WARN] No se encontró bloque Reverb HTML en {fname}")
        return False

    # 2. Ajustar padding-top del scroll container para que las 5 líneas de efectos no tapen la partitura
    txt = re.sub(
        r"padding-top:max\(\d+px, calc\(env\(safe-area-inset-top\) \+ \d+px\)\)",
        "padding-top:max(295px, calc(env(safe-area-inset-top) + 285px))",
        txt
    )

    # 3. Asegurar JS aplicarEfectoMidi / resetEfectosMidi (sin duplicar)
    if "function aplicarEfectoMidi" not in txt:
        marker = "    async function desbloquearKorgEK50"
        if marker in txt:
            txt = txt.replace(marker, FX_JS_BLOCK + "\n" + marker, 1)
        else:
            print(f"[WARN] No se encontró desbloquearKorgEK50 en {fname}")
    else:
        # Actualizar resetEfectosMidi a Rev 100 por defecto
        txt = txt.replace("await cambiarReverb(42);", "await cambiarReverb(100);")

    # 4. Ajustar reverbActual por defecto a 100
    txt = txt.replace("window.reverbActual = 42;", "window.reverbActual = 100;")

    with open(path, "w", encoding="utf-8") as f:
        f.write(txt)
    return True


def main():
    ok = 0
    for fn in FAVORITAS:
        if actualizar_cancion(fn):
            ok += 1
            print(f"[OK] {fn}")
    print(f"Total favoritas actualizadas: {ok}/{len(FAVORITAS)}")


if __name__ == "__main__":
    main()
