/**
 * GOOGLE APPS SCRIPT · Web Centro de Mayores Santa Eugenia
 * Pegar en tu Google Sheet -> Extensiones -> Apps Script -> Code.gs
 * Desplegar -> Nueva implementación -> Aplicación web:
 *   - Ejecutar como: Yo (tu cuenta)
 *   - Quién tiene acceso: Cualquier persona
 * Copia la URL /exec y pégala en APPS_SCRIPT_URL dentro de 15_FORMULARIO_ENTRADAS_WEB_MAYORES.html
 *
 * Opcional: para cambiar el código de clase sin tocar código:
 *   Configuración del proyecto -> Propiedades del script -> Añadir:
 *   Clave: PIN_AULA   Valor: 2026 (o los 4 dígitos que quieras)
 */

const SHEET_NAME = 'Entradas';
const MAX_PER_HOUR = 100;
const MAX_BAD_PIN_PER_HOUR = 20;
const ALLOWED_SECTIONS = [
  'excursiones', 'talleres', 'menu', 'normas', 'guias', 'juegos', 'multimedia'
];

function sanitizeCell(val, maxLen) {
  const limit = maxLen || 2000;
  let s = String(val == null ? '' : val).trim();
  if (s.length > limit) s = s.slice(0, limit);
  if (/^[=+\-@\t\r]/.test(s)) s = "'" + s;
  return s;
}

function jsonResponse(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  let lock = null;
  try {
    if (!e || !e.postData || !e.postData.contents) {
      return jsonResponse({ ok: false, error: 'Envío vacío.' });
    }
    const data = JSON.parse(e.postData.contents);

    // 1. Honeypot y tiempo mínimo obligatorio (anti-bot invisible)
    if (data.website && String(data.website).trim() !== '') {
      return jsonResponse({ ok: false, error: 'Envío rechazado.' });
    }
    if (typeof data.elapsedMs !== 'number' || !isFinite(data.elapsedMs) || data.elapsedMs < 3000) {
      return jsonResponse({ ok: false, error: 'Espera unos segundos antes de enviar.' });
    }

    // 2. Límite de tasa global por hora ANTES de validar el PIN (frena fuerza bruta)
    const cache = CacheService.getScriptCache();
    const hourStamp = Utilities.formatDate(new Date(), 'Europe/Madrid', 'yyyyMMddHH');
    const hourKey = 'hits_' + hourStamp;
    const badPinKey = 'badpin_' + hourStamp;
    const hits = Number(cache.get(hourKey) || '0');
    const badPins = Number(cache.get(badPinKey) || '0');
    if (hits >= MAX_PER_HOUR || badPins >= MAX_BAD_PIN_PER_HOUR) {
      return jsonResponse({ ok: false, error: 'Límite temporal de envíos o intentos alcanzado. Inténtalo más tarde.' });
    }
    cache.put(hourKey, String(hits + 1), 3600);

    // 3. Casilla RGPD obligatoria
    if (data.rgpdOk !== true) {
      return jsonResponse({ ok: false, error: 'Debes confirmar la casilla de privacidad (sin DNI ni teléfonos).' });
    }

    // 4. Código de clase en ScriptProperties (sin PIN por defecto en el código público)
    const props = PropertiesService.getScriptProperties();
    const expectedPin = String(props.getProperty('PIN_AULA') || '').trim();
    if (!expectedPin) {
      return jsonResponse({ ok: false, error: 'El profesor aún no ha configurado PIN_AULA en Propiedades del script.' });
    }
    if (String(data.pin || '').trim() !== expectedPin) {
      cache.put(badPinKey, String(badPins + 1), 3600);
      return jsonResponse({ ok: false, error: 'Código de clase incorrecto. Pregunta al profesor.' });
    }

    // 5. Validación de sección y campos permitidos
    const seccion = String(data.seccion || '').trim().toLowerCase();
    if (ALLOWED_SECTIONS.indexOf(seccion) === -1) {
      return jsonResponse({ ok: false, error: 'Sección no válida.' });
    }
    const titulo = sanitizeCell(data.titulo, 120);
    if (!titulo) {
      return jsonResponse({ ok: false, error: 'Escribe un título antes de enviar.' });
    }

    const rawCampos = (data.campos && typeof data.campos === 'object') ? data.campos : {};
    const cleanCampos = {};
    Object.keys(rawCampos).slice(0, 20).forEach(function (k) {
      cleanCampos[sanitizeCell(k, 40)] = sanitizeCell(rawCampos[k], 600);
    });

    // 6. Bloqueo de concurrencia para no pisar filas si pulsan varios a la vez
    lock = LockService.getScriptLock();
    if (!lock.tryLock(10000)) {
      return jsonResponse({ ok: false, error: 'El sistema está ocupado guardando otra ficha. Pulsa Enviar de nuevo.' });
    }

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    let sheet = ss.getSheetByName(SHEET_NAME);
    if (!sheet) {
      sheet = ss.insertSheet(SHEET_NAME);
      sheet.appendRow(['Fecha/Hora', 'ID', 'Sección', 'Título', 'Estado', 'Detalles (campos)', 'Resumen JSON']);
    }

    const id = 'ent_' + Date.now();
    const fechaHora = Utilities.formatDate(new Date(), 'Europe/Madrid', 'yyyy-MM-dd HH:mm:ss');
    const resumenTexto = Object.keys(cleanCampos)
      .filter(function (k) { return cleanCampos[k] !== ''; })
      .map(function (k) { return k + ': ' + cleanCampos[k]; })
      .join(' | ');

    sheet.appendRow([
      fechaHora,
      id,
      seccion,
      titulo,
      'pendiente',
      sanitizeCell(resumenTexto, 2000),
      sanitizeCell(JSON.stringify({ id: id, seccion: seccion, titulo: titulo, campos: cleanCampos }), 4000)
    ]);

    return jsonResponse({
      ok: true,
      id: id,
      mensaje: '¡Propuesta guardada correctamente en el Google Sheet del profesor!'
    });
  } catch (err) {
    return jsonResponse({ ok: false, error: 'No se pudo guardar la propuesta. Inténtalo de nuevo.' });
  } finally {
    if (lock) {
      try { lock.releaseLock(); } catch (e) {}
    }
  }
}

/**
 * Lectura segura de propuestas SOLO para el profesor desde el Backend (05B) o Antigravity.
 * Requiere configurar en Propiedades del script:
 *   Clave: PIN_PROFESOR   Valor: (tu clave privada de profesor, distinta de PIN_AULA)
 * Uso: GET ?pin=CLAVE_PROFESOR  (opcional: &estado=pendiente)
 */
function doGet(e) {
  try {
    const params = (e && e.parameter) ? e.parameter : {};
    const props = PropertiesService.getScriptProperties();
    const expectedProfPin = String(props.getProperty('PIN_PROFESOR') || '').trim();
    if (!expectedProfPin) {
      return jsonResponse({ ok: false, error: 'Falta configurar PIN_PROFESOR en Propiedades del script.' });
    }
    if (String(params.pin || '').trim() !== expectedProfPin) {
      return jsonResponse({ ok: false, error: 'Clave de profesor incorrecta.' });
    }

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheetByName(SHEET_NAME);
    if (!sheet) {
      return jsonResponse({ ok: true, total: 0, filas: [] });
    }

    const filtroEstado = String(params.estado || '').trim().toLowerCase();
    const values = sheet.getDataRange().getValues();
    const filas = [];
    for (let i = 1; i < values.length; i++) {
      const row = values[i];
      const estado = String(row[4] || '').trim().toLowerCase();
      if (filtroEstado && estado !== filtroEstado) continue;
      let json = null;
      try { json = JSON.parse(String(row[6] || '')); } catch (err) {}
      filas.push({
        fila: i + 1,
        fechaHora: String(row[0] || ''),
        id: String(row[1] || ''),
        seccion: String(row[2] || ''),
        titulo: String(row[3] || ''),
        estado: estado,
        detalles: String(row[5] || ''),
        datos: json
      });
    }
    return jsonResponse({ ok: true, total: filas.length, filas: filas });
  } catch (err) {
    return jsonResponse({ ok: false, error: 'No se pudieron leer las propuestas.' });
  }
}
