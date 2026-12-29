---
name: tezcatl-hermeneutico
description: >-
  Metodología y flujo de trabajo intelectual abierto, verificable y dialógico con IA
  (Tēzcatl Hermenéutico), inspirado en el tlamatini náhuatl (tēzcatl necoc xapo),
  Programming Historian y el Instructivo de uso de IA del Instituto Superior Bonó.
  Usar cuando el usuario quiera iniciar, desarrollar, auditar o documentar un ensayo,
  investigación o reflexión desde una semilla orgánica (notas de voz o texto propio)
  sin delegar la autoría a la IA, pasando por verificación estricta de fuentes,
  choque crítico socrático (tambaleo controlado) y reconstrucción hermenéutica de
  meta-preguntas.
---

# Tēzcatl Hermenéutico

> *Tēzcatl necoc xapo* — «un espejo horadado, pulido por ambos lados» (*Códice Matritense* / tradición náhuatl del *tlamatini*): una cara confronta y hace tambalear; la otra devuelve con nitidez tu propia voz; y la perforación central obliga a mirar **a través** hacia las fuentes reales.

## Reglas inviolables

1. **Cero sustitución de autoría:** Nunca redactar el ensayo, responder las preguntas ni construir la tesis en lugar del autor. La IA asiste en transcripción literal, auditoría de fuentes, crítica mayéutica, reconstrucción de preguntas, claridad editorial y trazabilidad.
2. **Verificación directa obligatoria:** Toda cita, número de página, carta, capítulo o dato editorial debe contrastarse directamente contra el documento primario (PDF, EPUB, URL oficial o foto de portada/colofón en `capturas-fuentes/`). Nunca dar por válidos metadatos provenientes de memoria o de herramientas RAG sin auditoría directa. Ver [references/auditoria-fuentes.md](./references/auditoria-fuentes.md).
3. **Privacidad y confidencialidad:** Antes de procesar cualquier texto o audio con IA, confirmar con el autor que no contiene datos personales, entrevistas, evaluaciones ni manuscritos confidenciales de terceros sin autorización.
4. **Transparencia continua:** Registrar cada uso acotado de IA en `METODOLOGIA_IA.md` y cada ajuste metodológico relevante en `BITACORA_PROCESO.md`.
5. **Sostenibilidad en formatos abiertos:** Trabajar en texto plano (Markdown + Git). Mantener binarios pesados (`audio/`, `capturas-fuentes/`, hojas imprimibles `.pdf`) fuera de Git mediante `.gitignore`, versionando únicamente las huellas criptográficas (`audio/CHECKSUMS.sha256`).

---

## Flujo de trabajo en 5 fases

### Fase 0 · Discernimiento previo *(Proporcionalidad)*
Acordar con el autor:
- Tipo de obra (ensayo académico, reflexión filosófica/teológica, proyecto digital, poesía).
- Qué etapas permanecen estrictamente humanas (pregunta motriz, criterio, apropiación oral, postura final).
- Inicializar el repositorio del proyecto usando [scripts/nuevo-ensayo.sh](./scripts/nuevo-ensayo.sh):
  ```bash
  ./scripts/nuevo-ensayo.sh <slug-proyecto> "<Título provisional>" [directorio-destino]
  ```

### Fase 1 · Semilla orgánica (`v0.1-organico`)
Basta con la voz viva del autor para constituir la semilla orgánica:
1. Guardar las grabaciones de génesis en `audio/` y registrar sus huellas:
   ```bash
   sha256sum audio/*.{mp3,m4a,ogg,wav,opus} 2>/dev/null > audio/CHECKSUMS.sha256
   ```
2. Realizar una **transcripción literal fiel** (sin corregir estilo ni añadir ideas) en `semilla.md`, declarando la herramienta de transcripción en `METODOLOGIA_IA.md`.
3. Sellar la base humana con etiqueta Git:
   ```bash
   git tag -a v0.1-organico -m "Semilla orgánica (audios + SHA-256 + transcripción literal)"
   ```
4. Recomendar al autor subir el repositorio a un servidor Git remoto (puede ser **privado** mientras madura) con `git push --tags` para contar con testigo temporal externo independiente del reloj local.

### Fase 2 · Auditoría directa de fuentes (`fuentes.md` + `capturas-fuentes/`)
1. Recibir fuentes del autor (PDFs, EPUBs, enlaces oficiales, fotos de portada/página legal/páginas citadas en `capturas-fuentes/`, o fichas preliminares por auditar).
2. Aplicar el protocolo de [references/auditoria-fuentes.md](./references/auditoria-fuentes.md): verificar literalmente texto, página impresa, capítulo/carta, fecha, destinatario y edición completa.
3. Catalogar en `fuentes.md` en formato **Chicago 17.ª ed.** distinguiendo explícitamente citas primarias de notas o comentarios secundarios de editores.

### Fase 3 · El espejo de dos caras (*Tēzcatl necoc xapo*)

Esta es la dinámica distintiva de la skill. Se ejecuta en **dos caras complementarias** (más un paso intermedio de afianzamiento cuando el autor necesite consolidar suelo):

#### Cara 1 — *El tambaleo* (Aceleración crítica / *elenchos* socrático)
* **Propósito:** Romper la adulación complaciente de la IA y revelar, desde el inicio, las tensiones conceptuales, grietas lógicas y objeciones fuertes entre la semilla y las fuentes verificadas.
* **Enmarcado ético obligatorio (regla anti-parálisis):** Antes de presentar las objeciones, explicitar al autor que este choque **no busca demoler la idea ni exigir defensa inmediata**, sino mapear dónde ya hay piso firme y dónde falta suelo antes de redactar.
* **Acción:** Formular 3–5 ejes de objeciones críticas y preguntas límite vinculadas por código a las citas verificadas de `fuentes.md`. Guardarlas en `preguntas-socraticas-etapa3.md` para retomarlas una vez afianzada la postura.

#### Cara 2 — *Espejo hermenéutico* (Meta-preguntas desde la propia voz)
* **Propósito:** Justo después del tambaleo, devolver el ritmo humano y hacer visible la arquitectura implícita que ya habita en la semilla orgánica (lógica hermenéutica de pregunta y respuesta).
* **Acción:**
  1. Tomar las **transcripciones literales** de los audios como **las respuestas ya dadas**.
  2. Reconstruir las **meta-preguntas implícitas (`[P1]`…`[Pn]`)** a las que cada fragmento de los audios ya estaba respondiendo, manteniendo íntegras las palabras del autor debajo de cada pregunta y enlazando los códigos de las citas verificadas correspondientes.
  3. Opcionalmente, redactar una ronda intermedia de **preguntas de afianzamiento** (`preguntas-afianzamiento-etapa2.md`) que ayuden a desplegar nociones sin presión defensiva.
  4. Si el autor desea trabajar en papel antes de grabar una nueva ronda de audio, generar una hoja de trabajo imprimible con [scripts/generar-hoja-pdf.py](./scripts/generar-hoja-pdf.py) (PangoCairo) y verificar visualmente todas sus páginas antes de entregarla.

#### Espiral oral de apropiación
Invitar al autor a grabar una nueva ronda de audio respondiendo nuevamente a las meta-preguntas (`[P1]`…`[Pn]`), ya habitando las citas exactas. Registrar nuevos `SHA-256`, transcribir literalmente, y solo cuando el autor sienta su voz afianzada regresar a las objeciones de la Cara 1 (`preguntas-socraticas-etapa3.md`).

### Fase 4 · Redacción, revisión abierta y verificación (`borrador.md`)
1. Desarrollar `borrador.md` desde las rondas de voz apropiada y `fuentes.md`.
2. Si la IA interviene para claridad, estructura, accesibilidad global o difusión, hacerlo en **rama o *commits* separados** (`git diff v0.1-organico..HEAD`) preservando el sello personal.
3. Verificar manualmente todas las citas y referencias, comprobar la **defendibilidad oral** (el autor puede sostener tesis, fuentes y decisiones de viva voz) y redactar la **Declaración metodológica y de transparencia** al final de `borrador.md`.

### Fase 5 · Publicación y preservación (`v1.0`)
1. Congelar la versión definitiva (`git tag -a v1.0 -m "Versión publicada"`).
2. Publicar en formatos abiertos (web semántica, PDF en repositorio con DOI como Zenodo, registro en ORCID) y decidir si abrir el repositorio Git como apéndice transparente del proceso.

---

## Referencias incluidas
- [references/marco-axiologico.md](./references/marco-axiologico.md) — Fundamento filosófico (*tlamatini* / *tēzcatl necoc xapo*), valores de *Programming Historian* y principios del *Instructivo Bonó*.
- [references/auditoria-fuentes.md](./references/auditoria-fuentes.md) — Checklist práctico de verificación directa frente a alucinaciones estructurales de herramientas IA/RAG.
- [resources/ensayo-abierto/](./resources/ensayo-abierto/) — Plantilla lista de repositorio intelectual.
