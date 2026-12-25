# 🔒 DOCUMENTO MAESTRO DE PRIVACIDAD BLINDADA (CORE v1.8)
*Documento vivo de conocimiento y auditoría técnica — Última actualización: 25/12/2026*  
*Ámbitos cubiertos: **Antigravity Alumnos (+65)** (`CURSO-IA`) y **Antigravity Empresa** (`00. ADAPTACION_EMPRESA_ANTIGRAVITY`)*

> **Objetivo de este documento:**  
> Consolidar en un único archivo exhaustivo todo nuestro protocolo de privacidad y anonimización local para: (1) servir como documentación de referencia permanente del proyecto, y (2) someterlo a una **auditoría crítica independiente (Red Team)** con **Gemini Neon** para detectar puntos ciegos, mejoras técnicas o riesgos no contemplados.

---

## 1. CONTEXTO Y PERFILES DE USUARIO

| Perfil | Entorno típico | Tipo de cuenta habitual | Documentos sensibles reales |
|---|---|---|---|
| **Alumno Senior (+65)** | PC Windows o Mac en casa; sin conocimientos técnicos de consola. | Cuenta personal gratuita / AI Plus / Pro (`@gmail.com`). | Analíticas médicas, informes de especialistas, prospectos, facturas de luz/gas, seguros, nóminas, Excel domésticos, recuerdos familiares. |
| **Consultor Senior (Empresa)** | PC Windows corporativo o Mac; usa Antigravity mientras llega licencia de Kiro/Kilo. | Cuenta personal (mientras tanto) o Workspace/GCP corporativo. | Requisitos de cliente, especificaciones funcionales, contratos bajo NDA, Excel de costes/rentabilidad. |

---

## 2. LAS 5 CONDICIONES OBLIGATORIAS DE PRIVACIDAD BLINDADA (CORE v1.8)

| # | Condición | Responsable / Carácter | Mecanismo implementado | Dónde está fijada |
|---:|---|---|---|---|
| **1** | **Solo con Antigravity** (no Gemini web abierto) para docs sensibles. | Obligatoria (curso y empresa). | Política de curso + aviso visible en cada reto y evaluador. | `core_vivo/AGENTS.md` / `GEMINI.md`, `Taller #11`, `01. SEGURIDAD_Y_LISTA_REVISION.html`. |
| **2** | **Carpetas locales del Kit** (`Salud/`, `Facturas_y_Contratos/`, `Recuerdos_70_80/`, `Mis_Excel/` en Alumnos; `02_FUENTES_DATOS/` y `03_INFORMES_SALIDA/` en Empresa). | Obligatoria siguiendo el despliegue del Kit. | Estructura de carpetas fuera de repositorios públicos + `.gitignore` (en Empresa ya bloquea `02_FUENTES_DATOS/` y `03_INFORMES_SALIDA/`). | Kit ZIP + `core_vivo/AGENTS.md` + `.gitignore`. |
| **3** | **`Telemetry Level → off`** en Ajustes de Antigravity (y desmarcar *Feedback/Edit Stats*, *Input Latency: 0*). | La realiza el usuario (1 vez). | Checklist previa en `Taller #11` y semáforo interactivo en Empresa (`01. SEGURIDAD_Y_LISTA_REVISION.html`). | Guía de Seguridad + Evaluador Semáforo. |
| **4** | **Anonimizado 100 % en local ANTES de leerlo con IA** (`anonimizar_pdf_local.py` / `anonimizar_documentos.py` / `ANONIMIZADOR_LOCAL.html`). | Usuario + freno en Core. | Scripts locales offline (cero nube, cero `pip install`). **Regla de freno:** si el usuario pide leer un PDF sensible que NO termine en `_anonimizado.pdf`, Antigravity **se detiene y recuerda anonimizarlo primero** (salvo confirmación expresa de datos ficticios). | `core_vivo/AGENTS.md`, `core_vivo/anonimizar_pdf_local.py`, `Taller #11` (repetido en cada reto). |
| **5** | **Cero subidas manuales y solo `*_anonimizado`** (nunca el original). | Escrita a fuego en Core `v1.8`. | Prohibición explícita en `AGENTS.md`/`GEMINI.md` de procesar, citar o subir originales sensibles a GitHub/Google. | `core_vivo/AGENTS.md` y `GEMINI.md` (Alumnos, Empresa y espejo legacy `7. MAPA_GESTION_PROYECTO_CON_IA/core_vivo/`). |

**Condición adicional 6 (Empresa · Core v1.8):** **Diccionario vivo en bucle** — antes de cada nuevo lote de requisitos/PDFs de cliente, el consultor revisa 5 s la copia `*_anonimizado`; si falta alguna etiqueta, **NO pega el valor real** en el chat, sino solo el nombre de la etiqueta para incorporarla y repetir la prueba.

---

## 3. ARQUITECTURA TÉCNICA REAL DE LAS 3 HERRAMIENTAS LOCALES

### 3.1 `core_vivo/anonimizar_pdf_local.py` (PDFs digitales — 100 % offline)
* **Ubicaciones:**
  * `CURSO-IA/CLASES/ECOSISTEMA_GOOGLE_IA/1. GEMINI/anonimizar_pdf_local.py`
  * `CURSO-IA/CLASES/ECOSISTEMA_GOOGLE_IA/4. ANTIGRAVITY/core_vivo/anonimizar_pdf_local.py`
  * `CURSO-IA/CLASES/7. MAPA_GESTION_PROYECTO_CON_IA/core_vivo/anonimizar_pdf_local.py`
  * `00. ADAPTACION_EMPRESA_ANTIGRAVITY/core_vivo/anonimizar_pdf_local.py`
* **Extracción de texto en cascada (cero instalaciones externas):**
  1. **macOS nativo:** `PDFKit` de Apple vía `osascript -l JavaScript` (probado en PDFs reales de Sanitas y Eurofins Megalab).
  2. **Alternativa si existe:** `pdftotext -layout`.
  3. **Fallback multiplataforma:** extractor puro Python con `zlib` sobre bloques `BT ... ET` (`Tj` / `TJ`).
* **Normalización:** `unicodedata.normalize("NFC", txt)` para evitar `?` en tildes/eñes (bug detectado y resuelto en la prueba real de Megalab `2026.10.05`).
* **Reglas de ocultación automáticas actuales:**
  * **Universales:** `IBAN`, `Tarjeta (16 dígitos)`, `NIE`, `DNI (8 dígitos + letra)`, `Correo electrónico`, `Teléfono español` (`+34` / `6xx/7xx/8xx/9xx`, 2 formatos).
  * **Etiquetas médicas/seguros españoles:** `Paciente:`, `Nombre y apellidos:`, `Nombre:`, `Apellidos:`, `Titular:`, `Asegurado:`, `Solicitante:`, `Fecha de nacimiento:` / `F. Nac.:`, `Domicilio:` / `Dirección:` / `C.P.:`, `C/` / `Calle` / `Avda.` / `Pza.` / `Paseo`, `Póliza:`, `NHC:`, `N.º Historia:`, `SIP:`, `CIP:`, `NASS:`, `Seguridad Social:`, `Edad:`.
  * **Segunda pasada automática (cabeceras/pies sin etiqueta):** memoriza los nombres capturados en la portada, admite formato `APELLIDO1 APELLIDO2, NOMBRE`, filtra palabras comunes/médicas y meses (`stop_tokens`, tokens `≥ 4` letras) y sustituye todas las repeticiones en el resto de páginas con límite de palabra (`[NOMBRE OCULTO]`).
  * **Fechas de nacimiento sin etiqueta:** `DD/Mes/AAAA` solo cuando el año `< 2010` (para tapar p. ej. `13/Ene/1959` y mantener visibles fechas actuales de análisis como `5/Oct/2026`).
  * **Diccionario personal/manual:** `--palabras "a,b,c"` o archivo local `diccionario_anonimizar.txt` junto al PDF.
* **Salida:** genera un PDF nuevo A4 (`ANONIMIZADOS/<nombre>_anonimizado.pdf`) mediante escritor PDF nativo en Python estándar (`%PDF-1.4`, fuente Helvetica WinAnsi) **sin modificar jamás el original**.

### 3.2 `1. GEMINI/ANONIMIZADOR_LOCAL.html` (Navegador — 100 % offline)
* Funciona íntegramente en la memoria del navegador (incluso con el Wi-Fi apagado).
* Acepta texto pegado (`Ctrl+A`/`Ctrl+C` desde un PDF o mensaje de WhatsApp) o archivo `.txt/.csv/.md`.
* Oculta `IBAN`, `Tarjeta`, `DNI/NIE`, `Correo`, `Teléfono` + palabras personalizadas separadas por comas, y permite copiar o descargar `documento_anonimizado.txt`.

### 3.3 `04_COMANDOS/anonimizar_documentos.py` (Antigravity Empresa — `.docx/.txt/.md/.csv`)
* Procesa archivos Word `.docx` en local manipulando el XML dentro del ZIP (`zipfile` estándar de Python) y `.txt/.md/.csv` usando `04_COMANDOS/diccionario_anonimizar.txt`.
* No procesa `.pdf` (por eso ahora se complementa con `core_vivo/anonimizar_pdf_local.py`).

---

## 4. RESULTADOS DE PRUEBAS REALES REALIZADAS (25/12/2026)

1. **Sanitas (`2022 02 12 RSM Hombro decho Javi.pdf` · 2 págs.):**
   * *V1:* `PDFKit` extrajo `1.859` caracteres; solo ocultó el teléfono (no pilló nombre, apellidos, fecha nac. ni domicilio).
   * *V2 (con etiquetas médicas españolas):* **validado OK por el usuario** (ocultó nombre, apellidos, fecha nac., domicilio y teléfono).
2. **Eurofins Megalab (`Javier Analítica. 2026.10.05.pdf` · 4 págs. originales → 3 págs. limpias):**
   * *V2:* ocultó nombre en portada, pero lo dejó visible en las cabeceras de las páginas siguientes.
   * *V3 (con segunda pasada automática):* **pilló cabeceras**, pero se detectaron 3 bugs: acentos como `?` (NFD), falsos positivos en palabras médicas/meses (`riesgo`, `médico`, `debe`, `Oct`) y fecha `13/Ene/1959` sin etiqueta.
   * *V4 (actual):* añadidos `unicodedata.normalize("NFC")`, `stop_tokens` + mínimo `4` letras, y regex `DD/Mes/AAAA` `< 2010`.

---

## 5. LABORATORIO COMUNITARIO DE PRIVACIDAD TOTAL (EN BUCLE)

* **Alumnos (`Taller #11` · `RETOS_NAVIDAD_ANTIGRAVITY_CARPETAS.html`):**
  * Nuevo reto destacado: **«🕵️ Laboratorio de Búsqueda de Datos para Privacidad Total»**.
  * El alumno prueba PDFs propios (salud, facturas, seguros, nóminas) **100 % en local** (sin miedo: Antigravity no lee el original ni sube nada a Google).
  * **Prompt A:** lanza `anonimizar_pdf_local.py` en local.
  * **Prompt B (bucle):** si queda una etiqueta visible, el alumno le dice a Antigravity **solo el nombre de la etiqueta** para añadirla y repetir hasta limpiar al 100 %.
  * **Contribución al Core:** el alumno escribe en el Tablón de Classroom únicamente `tipo de documento + etiqueta nueva` (jamás el PDF ni datos reales).
* **Empresa (`01. SEGURIDAD_Y_LISTA_REVISION.html`):** misma dinámica de **Diccionario Vivo en bucle** para requisitos y PDFs de cliente.

---

## 6. MODELADO DE AMENAZAS Y PUNTOS DÉBILES YA CONOCIDOS

| Riesgo / Punto débil | Severidad | Estado actual |
|---|---|---|
| **Texto anonimizado SÍ viaja cifrado (HTTPS) a servidores Google** cuando Antigravity lee el `*_anonimizado.pdf`. | Baja–Media (en cuenta personal) | Mitigado por anonimización previa + `Telemetry Level → off`. No es *offline* absoluto. |
| **Falsas seguridades: `AGENTS.md` es un guardrail blando (instrucción LLM)**, no un bloqueo duro del sistema operativo. | Media | Antigravity puede obedecerlo, pero un despiste humano o *prompt injection* en un documento externo podría saltárselo si no hay refuerzo técnico. |
| **PDFs escaneados como imagen** (fotos metidas en PDF). | Media | `anonimizar_pdf_local.py` avisa y para (`exit 2`), pero **no tiene OCR local** todavía. |
| **Windows sin `PDFKit` ni `pdftotext`** cae al fallback `zlib`, que falla con PDFs modernos con fuentes CID / ToUnicode comprimidas. | Alta (para alumnos Windows) | Pendiente de probar en Windows real y definir alternativa nativa (PowerShell / Edge / librería opcional o instrucción clara). |
| **Falsos negativos por formatos nuevos** (facturas de luz/gas, CUPS, bancos, seguros, nóminas, **apellidos de 3 letras**, nombres en *mayúsculas con otra tipografía*, **nombres de médicos/centros**). | Media | Mitigado con revisión visual de 5 s + Laboratorio Comunitario. |
| **`.gitignore` de alumnos** no siempre incluye `Salud/`, `Facturas_y_Contratos/`, `Recuerdos_70_80/`, `Mis_Excel/` por defecto. | Media–Alta | Riesgo real de `git add .` accidental si un alumno crea esas carpetas dentro de un repo conectado a GitHub. |
| **Fuga en el propio nombre del archivo** (ej. `Javier Analítica. 2026.10.05.pdf`). | Baja–Media | **¡Importante!** La cabecera del PDF anonimizado imprime `stem` (`Javier Analítica. 2026.10.05`) en el título de cada página! |
| **Metadatos internos del PDF / `document.title`**, `Directora Técnica: Dra. ...`, o **direcciones sin prefijo `C/`**. | Baja–Media | El PDF generado nuevo limpia metadatos del original, pero la línea del centro/calle/médico aún puede colarse en el cuerpo de texto. |

---

## 7. PREGUNTAS CONCRETAS DE AUDITORÍA PARA GEMINI NEON (RED TEAM)

Al auditar este documento en **Gemini Neon**, por favor analiza sin complacencia y con soluciones prácticas (cero instalaciones pesadas, apto para seniors +65 y consultores Windows/Mac):

1. **¿Qué vectores de fuga de datos seguimos dejando abiertos** en `anonimizar_pdf_local.py` (incluyendo el nombre del archivo en la cabecera del PDF generado, direcciones sin prefijo, DNI/CIF/NSS/CUPS, médicos, centros de salud, nombres de 3 letras, etc.)?
2. **¿Cómo hacer robusto el anonimizador en Windows** sin depender de macOS `PDFKit` y sin obligar a instalar paquetes complejos (`pip install` prohibido en la medida de lo posible)?
3. **¿Cómo pasar de un «guardrail blando» (`AGENTS.md`) a una defensa técnica más dura** en Antigravity (p. ej. `.gitignore` en carpetas sensibles, nombres de archivo genéricos `doc_anon_001.pdf`, `hooks` si aplican, separación física de repositorios)?
4. **En `anonimizar_pdf_local.py`,** ¿tiene sentido añadir **un modo de «lista blanca» / tabla de valores numéricos** para analíticas, o **un modo de comprobación posterior (self-check)** que avise antes de abrir si detecta posibles nombres propios o códigos largos?
5. **Revisión de la política para cuentas personales vs. Workspace/GCP en Empresa:** ¿qué afirmaciones debemos matizar para no dar ninguna falsa sensación de cumplimiento RGPD/NDA?
6. **Propuesta de Top 5 mejoras priorizadas** (impacto vs. facilidad) para **Core `v1.9`**.
