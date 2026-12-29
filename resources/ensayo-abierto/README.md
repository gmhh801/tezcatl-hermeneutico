# {{TITULO}}

- **Autor:** *[Tu nombre]* *(ORCID: ...)*
- **Afiliación:** *[Institución / proyecto]*
- **Fecha de inicio:** {{FECHA}}
- **Tipo de obra:** Ensayo académico / Reflexión *(ajustar: ensayo | proyecto digital | poesía)*
- **Licencia prevista:** CC BY-SA 4.0 *(o la que corresponda a tu obra)*
- **Estado actual:** `Fase 1 · Semilla orgánica`

---

## Lista de control · Tēzcatl Hermenéutico

### Fase 0 · Discernimiento previo *(Proporcionalidad)*
- [ ] Definir qué decisiones permanecen siempre humanas (pregunta, criterio, verificación y voz propia).

### Fase 1 · Semilla orgánica (`v0.1-organico`)
- [ ] Guardar grabaciones de génesis en [`audio/`](./audio/) y registrar sus huellas en `audio/CHECKSUMS.sha256`.
- [ ] Volcar la transcripción literal fiel en [`semilla.md`](./semilla.md) *(declarando la herramienta en [`METODOLOGIA_IA.md`](./METODOLOGIA_IA.md))*.
- [ ] Sellar la semilla orgánica y respaldar en servidor Git remoto (puede ser privado mientras madura):
  ```bash
  git tag -a v0.1-organico -m "Semilla orgánica (audios + SHA-256 + transcripción literal)"
  git push --tags
  ```

### Fase 2 · Auditoría directa de fuentes
- [ ] Reunir PDFs, EPUBs o fotos de portada/colofón/páginas en [`capturas-fuentes/`](./capturas-fuentes/).
- [ ] Verificar cada cita directamente contra su fuente primaria y catalogar en [`fuentes.md`](./fuentes.md) (Chicago 17.ª ed.).

### Fase 3 · El espejo de dos caras (*Tēzcatl necoc xapo*)
- [ ] **Cara 1 — El tambaleo (crítica socrática):** confrontar la semilla con objeciones fuertes y guardarlas en `preguntas-socraticas-etapa3.md`.
- [ ] **Cara 2 — Espejo hermenéutico:** reconstruir las meta-preguntas implícitas tomando las transcripciones como respuestas; opcionalmente imprimir hoja de trabajo.
- [ ] Grabar nueva ronda de audio respondiendo a las meta-preguntas con las citas exactas delante, afianzar nociones y regresar a las objeciones de la Cara 1.
- [ ] Registrar aprendizajes y cambios del método en [`BITACORA_PROCESO.md`](./BITACORA_PROCESO.md).

### Fase 4 · Redacción, revisión abierta y verificación
- [ ] Desarrollar [`borrador.md`](./borrador.md) desde la voz apropiada y `fuentes.md`, manteniendo trazabilidad en Git (`git diff v0.1-organico..HEAD`).
- [ ] Verificar manualmente cada cita y comprobar **defendibilidad oral**.
- [ ] Completar la **Declaración metodológica y de transparencia** al cierre de `borrador.md`.

### Fase 5 · Publicación y preservación (`v1.0`)
- [ ] Etiquetar versión definitiva (`git tag -a v1.0 -m "Versión publicada"`).
- [ ] Publicar en formatos abiertos (web, repositorio con DOI como Zenodo, ORCID).
