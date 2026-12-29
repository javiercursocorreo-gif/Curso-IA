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
const DEFAULT_PIN = '2026';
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

    // 1. Honeypot y tiempo mínimo (anti-bot invisible)
    if (data.website && String(data.website).trim() !== '') {
      return jsonResponse({ ok: false, error: 'Envío rechazado.' });
    }
    if (typeof data.elapsedMs === 'number' && data.elapsedMs < 3000) {
      return jsonResponse({ ok: false, error: 'Espera unos segundos antes de enviar.' });
    }

    // 2. Casilla RGPD obligatoria
    if (data.rgpdOk !== true) {
      return jsonResponse({ ok: false, error: 'Debes confirmar la casilla de privacidad (sin DNI ni teléfonos).' });
    }

    // 3. Código de clase (4 dígitos) en ScriptProperties
    const props = PropertiesService.getScriptProperties();
    const expectedPin = String(props.getProperty('PIN_AULA') || DEFAULT_PIN).trim();
    if (String(data.pin || '').trim() !== expectedPin) {
      return jsonResponse({ ok: false, error: 'Código de clase incorrecto. Pregunta al profesor.' });
    }

    // 4. Límite de tasa por hora (100/hora para toda la clase)
    const cache = CacheService.getScriptCache();
    const hourKey = 'hits_' + Utilities.formatDate(new Date(), 'Europe/Madrid', 'yyyyMMddHH');
    const hits = Number(cache.get(hourKey) || '0');
    if (hits >= MAX_PER_HOUR) {
      return jsonResponse({ ok: false, error: 'Se alcanzó el límite temporal de envíos. Inténtalo más tarde.' });
    }
    cache.put(hourKey, String(hits + 1), 3600);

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
