# Protocolo de auditoría directa de fuentes (Anti-alucinación)

> **Lección empírica:** Incluso herramientas cerradas que operan únicamente sobre documentos cargados por el usuario (sistemas RAG como NotebookLM) pueden extraer citas textualmente correctas mientras **alucinan silenciosamente sus metadatos**: cruzan el encabezado de una carta con el texto de otra, atribuyen un párrafo al capítulo equivocado, empalman fragmentos separados por varias páginas con `...` o mezclan comentarios del editor con palabras del autor primario.

Por ello, **ninguna ficha bibliográfica generada por IA pasa a `fuentes.md` sin auditoría directa**.

---

## Lista de verificación obligatoria por cada cita

1. **Acceso al documento primario:**
   - Localizar el archivo original (PDF, EPUB, URL oficial) o la foto de **portada + página legal/colofón + página citada** en `capturas-fuentes/`.
2. **Comprobación literal del texto:**
   - Confirmar que la cita existe palabra por palabra.
   - Si hay puntos suspensivos (`...` o `[...]`), comprobar si unen oraciones contiguas o si saltan varias páginas/secciones (en cuyo caso deben separarse o indicar ambas páginas explícitamente).
3. **Comprobación de ubicación exacta:**
   - **Página impresa vs. página PDF:** citar siempre la **numeración impresa** del libro o artículo (no el índice interno del visor PDF cuando difieran).
   - **Capítulos / cartas / secciones:** verificar el encabezado inmediatamente anterior al pasaje en el archivo original (en EPUB, revisar el archivo `.xhtml` exacto y su título `<h1/h2>`).
   - **Fecha y destinatario (epistolarios/archivos):** verificarlos directamente en la cabecera de la carta.
4. **Distinción entre voz primaria y voz secundaria:**
   - Comprobar si el pasaje pertenece al **autor primario** o a una **introducción, glosa o nota al pie del editor/traductor**. Si es secundario, marcarlo explícitamente y buscar, cuando exista, la cita primaria original.
5. **Metadatos editoriales completos (Chicago 17.ª ed.):**
   - Autor(es) completos, título y subtítulo, traductor/editor, volumen, ciudad, editorial, año (y colofón si difiere), ISBN o DOI/URL oficial.
   - Si falta algún dato en el extracto, revisar las páginas 1–6 y las últimas páginas del PDF/libro antes de escribir «sin datos».

## Registro transparente
Cuando una fuente haya pasado por una herramienta preliminar (p. ej. NotebookLM) y luego haya sido auditada directamente, registrar ambos pasos en `METODOLOGIA_IA.md` y documentar cualquier discrepancia relevante en `BITACORA_PROCESO.md`.
