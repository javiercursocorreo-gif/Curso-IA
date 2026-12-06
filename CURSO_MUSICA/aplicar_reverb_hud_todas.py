#!/usr/bin/env python3
"""Inyecta la fila de 5 botones de Reverb (CC91: 25/42/75/100/127) en todas las canciones con HUD."""
import glob
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

REVERB_ROW = """
            <!-- LÍNEA 3: 5 GRADOS DE REVERB EN DIRECTO (CC91) -->
            <div style="display:flex; align-items:center; gap:6px; justify-content:center; width:100%; flex-wrap:wrap;">
                <span style="color:#a78bfa; font-weight:800; font-size:0.76rem; letter-spacing:0.04em;">REVERB:</span>
                <button class="hud-reverb-btn" data-reverb="25" onclick="cambiarReverb(25, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:6px 10px; min-height:34px; border-radius:7px; font-weight:800; font-size:0.78rem; cursor:pointer; touch-action:manipulation; pointer-events: auto;" title="Reverb suave / íntimo (CC91 = 25)">
                    🔈 Rev 25
                </button>
                <button class="hud-reverb-btn active-reverb" data-reverb="42" onclick="cambiarReverb(42, this)" style="background:linear-gradient(180deg, #7c3aed 0%, #5b21b6 100%); color:#ffffff; border:1px solid #a78bfa; padding:6px 10px; min-height:34px; border-radius:7px; font-weight:800; font-size:0.78rem; cursor:pointer; touch-action:manipulation; pointer-events: auto;" title="Reverb estándar cálido (CC91 = 42)">
                    🌊 Rev 42
                </button>
                <button class="hud-reverb-btn" data-reverb="75" onclick="cambiarReverb(75, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:6px 10px; min-height:34px; border-radius:7px; font-weight:800; font-size:0.78rem; cursor:pointer; touch-action:manipulation; pointer-events: auto;" title="Reverb amplio tipo sala (CC91 = 75)">
                    🏛️ Rev 75
                </button>
                <button class="hud-reverb-btn" data-reverb="100" onclick="cambiarReverb(100, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:6px 10px; min-height:34px; border-radius:7px; font-weight:800; font-size:0.78rem; cursor:pointer; touch-action:manipulation; pointer-events: auto;" title="Reverb catedral intenso (CC91 = 100)">
                    ⛪ Rev 100
                </button>
                <button class="hud-reverb-btn" data-reverb="127" onclick="cambiarReverb(127, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:6px 10px; min-height:34px; border-radius:7px; font-weight:800; font-size:0.78rem; cursor:pointer; touch-action:manipulation; pointer-events: auto;" title="Reverb máximo envolvente (CC91 = 127)">
                    🌌 Rev 127
                </button>
            </div>
"""

REVERB_JS = """    window.reverbActual = 42;
    async function cambiarReverb(valor, btn = null) {
        window.reverbActual = valor;
        if (btn && typeof dispararDestelloBoton === 'function') dispararDestelloBoton(btn);
        document.querySelectorAll('.hud-reverb-btn').forEach(b => {
            b.classList.remove('active-reverb');
            b.style.background = '#1e293b';
            b.style.color = '#cbd5e1';
            b.style.borderColor = '#475569';
            b.style.boxShadow = 'none';
            if (parseInt(b.getAttribute('data-reverb'), 10) === valor) {
                b.classList.add('active-reverb');
                b.style.background = 'linear-gradient(180deg, #7c3aed 0%, #5b21b6 100%)';
                b.style.color = '#ffffff';
                b.style.borderColor = '#a78bfa';
                b.style.boxShadow = '0 0 12px rgba(167,139,250,0.6)';
            }
        });
        if (!midiOutput && (!midiAccessInstance || (typeof obtenerSalidasDisponibles === 'function' && obtenerSalidasDisponibles().length === 0))) {
            if (typeof conectarMIDI === 'function') await conectarMIDI();
        }
        try {
            [0, 1, 2, 3, 15].forEach(ch => {
                enviarMidiGlobal([0xB0 | ch, 0x5B, valor]);
            });
            const log = document.getElementById('log-midi');
            if (log) log.innerHTML = `🌊 Reverb ajustado en directo a <b>CC91 = ${valor}</b>.`;
        } catch(e) {
            console.error('Error al cambiar reverb:', e);
        }
    }

"""

def procesar_archivo(path):
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read()

    if "hud-reverb-btn" in txt:
        return False

    pos_hud = -1
    for marker in ('id="hud-top-fixed"', 'id="hud-header-container"', 'id="modal-partitura-fullscreen"'):
        idx = txt.find(marker)
        if idx != -1:
            if marker == 'id="modal-partitura-fullscreen"':
                sub = txt.find('flex-direction:column; align-items:center;', idx)
                if sub != -1:
                    pos_hud = sub
                    break
            else:
                pos_hud = idx
                break

    if pos_hud == -1:
        return False

    pos_modal = -1
    for cont_marker in (
        'id="modal-score-scroll-container"',
        'id="modal-cifraclub-scroll-container"',
        'id="modal-musescore-scroll-container"',
        '<!-- CONTENEDOR',
    ):
        m_idx = txt.find(cont_marker, pos_hud)
        if m_idx != -1 and (pos_modal == -1 or m_idx < pos_modal):
            pos_modal = m_idx

    if pos_modal == -1:
        return False

    bloque_entre = txt[pos_hud:pos_modal]
    ultimo_cierre = bloque_entre.rfind("</div>")
    if ultimo_cierre == -1:
        return False

    idx_insert = pos_hud + ultimo_cierre
    txt = txt[:idx_insert] + REVERB_ROW + "        " + txt[idx_insert:]

    # Ajustar padding-top inline o CSS del modal para que las 3 filas del HUD no tapen la letra
    txt = re.sub(
        r'(<div id="modal-(?:score|cifraclub)-scroll-container"[^>]*?)padding-top:max\(\d+px,\s*calc\(env\(safe-area-inset-top\)\s*\+\s*\d+px\)\)',
        r'\1padding-top:max(165px, calc(env(safe-area-inset-top) + 160px))',
        txt,
    )
    txt = re.sub(
        r'(#modal-score-scroll-container\s*\{[^}]*?)padding-top:\s*max\(\d+px,\s*calc\(env\(safe-area-inset-top\)\s*\+\s*\d+px\)\)',
        r'\1padding-top: max(165px, calc(env(safe-area-inset-top) + 160px))',
        txt,
    )

    # Hacer que cargarKeyboardSet respete window.reverbActual
    txt = re.sub(
        r'enviarMidiGlobal\(\[0xB0 \| ch, 0x5B, (?:\d+|revSend|rev)\]\);',
        "enviarMidiGlobal([0xB0 | ch, 0x5B, (typeof window.reverbActual === 'number') ? window.reverbActual : 42]);",
        txt,
    )

    # Insertar cambiarReverb antes de desbloquearKorgEK50
    if "async function cambiarReverb" not in txt:
        marker = "    async function desbloquearKorgEK50"
        if marker in txt:
            txt = txt.replace(marker, REVERB_JS + marker, 1)
        else:
            txt = txt.replace("</script>", REVERB_JS + "</script>", 1)

    with open(path, "w", encoding="utf-8") as f:
        f.write(txt)
    return True

def main():
    archivos = sorted(glob.glob(os.path.join(BASE_DIR, "CANCION_*.html")))
    actualizados = []
    for a in archivos:
        if procesar_archivo(a):
            actualizados.append(os.path.basename(a))
    print(f"✅ Reverb añadido en {len(actualizados)} canciones:")
    for nombre in actualizados:
        print("  -", nombre)

if __name__ == "__main__":
    main()
