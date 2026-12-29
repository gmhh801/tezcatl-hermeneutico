![Banner editorial de Tēzcatl Hermenéutico: un espejo circular de obsidiana negra horadado en el centro (tēzcatl necoc xapo) sobre fondo marfil tipo papel amate, atravesado por trazos geométricos a la izquierda que se transforman en líneas orgánicas de tinta negra, rojo cochinilla y dorado a la derecha, junto al título TĒZCATL HERMENÉUTICO y el subtítulo tēzcatl necoc xapo · metodología abierta.](./assets/tezcatl-hermeneutico-banner.jpg)

# Tēzcatl Hermenéutico

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25742779.svg)](https://doi.org/10.5281/zenodo.25742779)

**Skill y metodología abierta para el trabajo intelectual dialógico, verificable y no sustitutivo con Inteligencia Artificial.**

> *Tēzcatl necoc xapo* — «un espejo horadado, pulido por ambos lados».  
> En los testimonios nahuas del *Códice Matritense* (estudiados por Miguel León-Portilla en *La filosofía náhuatl estudiada en sus fuentes*), el sabio o maestro (**tlamatini** / **teixtlamachtiani**) no piensa en lugar del aprendiz ni le fabrica un rostro artificial: le pone delante un **espejo pulido por ambos lados y perforado en el centro** para que tome conciencia de sí, adquiera rostro y corazón (*in ixtli, in yollotl*) y aprenda a mirar con lucidez la realidad.

---

## ¿Qué problema aborda?

La mayoría de los flujos actuales con IA caen en dos extremos estériles:
1. **Delegación opaca y complaciente:** la IA aplaude cualquier idea incipiente, «rellena» vacíos argumentales con prosa genérica y produce alucinaciones sutiles en citas, capítulos o páginas —incluso cuando se usan herramientas cerradas sobre documentos propios (RAG).
2. **Rechazo rígido o vigilancia artificial:** intentar demostrar «pureza humana» mediante controles policiales (como detectores automáticos de IA o grabaciones interminables de pantalla) que no son técnicamente concluyentes y asfixian el pensamiento vivo.

**Tēzcatl Hermenéutico** propone una tercera vía nacida de la práctica real y sustentada en tres pilares:
- La figura pedagógica del ***tlamatini*** (*tēzcatl necoc xapo*).
- Los valores de infraestructura abierta, sostenibilidad, revisión transparente y citación rigurosa de [**Programming Historian**](https://programminghistorian.org/en/about).
- El marco ético de centralidad de la persona, proporcionalidad, verificación estricta, sello personal y defendibilidad oral del **Instructivo para el uso de la IA del Instituto Superior Pedro Francisco Bonó** (2026).

---

## Cómo funciona: el espejo de dos caras

```text
[0. Discernimiento] → [1. Semilla orgánica] → [2. Auditoría directa] → [3. Tēzcatl (dos caras)] → [4. Borrador + Diff] → [5. Publicación]
     (qué NO hace        (audio + SHA-256 +      (PDF/EPUB/fotos:         Cara 1: Tambaleo crítico      (rama separada,         (v1.0, formatos
        la IA)            transcripción literal    cero alucinaciones)     Cara 2: Meta-preguntas        defensa oral y          abiertos, DOI)
                            → v0.1-organico)                               sobre tu propia voz)          transparencia)
```

### La dinámica central de la Fase 3 (dos caras complementarias)
1. **Cara 1 · El tambaleo *(aceleración crítica / elenchos socrático)*:** antes de redactar, la IA confronta deliberadamente tu semilla con objeciones fuertes y preguntas límite (enmarcadas éticamente para despertar lucidez, no parálisis). Ese tambaleo revela dónde ya hay piso y dónde falta suelo.
2. **Cara 2 · El espejo hermenéutico *(meta-preguntas desde tu voz)*:** acto seguido, la IA baja el ritmo, toma tus **transcripciones literales como respuestas** y reconstruye las **meta-preguntas implícitas** a las que ya estabas respondiendo, enlazadas a tus citas verificadas (y opcionalmente exportadas a una hoja imprimible en PDF). Así vuelves a hablar o escribir con calma, apropiándote poco a poco de conceptos y fuentes antes de volver, ya desde suelo firme, a responder las objeciones de la Cara 1.

---

## Estructura del repositorio

```text
tezcatl-hermeneutico/
├── SKILL.md                        # Instrucciones ejecutables de la skill (estándar Agent Skills / Antigravity)
├── README.md                       # Presentación general e instalación
├── CITATION.cff                    # Metadatos citables (CFF 1.2.0)
├── LICENSE                         # Resumen de licencia dual (CC BY-SA 4.0 + MIT)
├── LICENSE-DOCS                    # Licencia CC BY-SA 4.0 (metodología, SKILL.md y plantillas)
├── LICENSE-CODE                    # Licencia MIT (scripts)
├── references/
│   ├── marco-axiologico.md         # Fundamentos: tlamatini, Programming Historian e Instructivo Bonó
│   └── auditoria-fuentes.md        # Protocolo de verificación directa contra alucinaciones bibliográficas
├── resources/
│   └── ensayo-abierto/             # Plantilla reutilizable de repositorio para ensayos e investigaciones
└── scripts/
    ├── nuevo-ensayo.sh             # Crea un nuevo proyecto con Git inicializado en segundos
    └── generar-hoja-pdf.py         # Genera hojas de trabajo imprimibles (PDF vectorial vía PangoCairo)
```

---

## Instalación y uso

### 1. Como skill en Antigravity / agentes compatibles con `SKILL.md`
Clona el repositorio y enlázalo en tu carpeta de skills (`.agents/skills/`):

```bash
git clone https://github.com/gmhh801/tezcatl-hermeneutico.git
mkdir -p ~/.agents/skills
ln -s "$(pwd)/tezcatl-hermeneutico" ~/.agents/skills/tezcatl-hermeneutico
```

### 2. Iniciar un nuevo ensayo o investigación desde la plantilla
```bash
./scripts/nuevo-ensayo.sh mi-ensayo "Título provisional de mi ensayo"
```
Por defecto crea el repositorio Git en `~/Proyectos/escritura/mi-ensayo` (puedes pasar una tercera ruta como destino personalizado).

### 3. Generar una hoja de trabajo imprimible (opcional)
Requiere Python 3 con `pycairo` y `PyGObject` (`Pango` / `PangoCairo`), disponibles de serie en la mayoría de escritorios Linux:

```bash
python3 scripts/generar-hoja-pdf.py ruta/hoja.json ruta/salida.pdf
```

---

## Autoría y citación

- **Autor:** Geovani Misael Hernández ([ORCID 0009-0005-8161-5166](https://orcid.org/0009-0005-8161-5166))
- **Afiliación:** Instituto Superior Pedro Francisco Bonó
- **Portafolio:** [gmhh801.github.io](https://gmhh801.github.io/)

Consulta [`CITATION.cff`](./CITATION.cff) para los metadatos de citación académica.

## Licencias y nota de transparencia

Este proyecto adopta una **licencia dual**:
- **Metodología, `SKILL.md`, documentación y plantillas (`references/`, `resources/`, `assets/`):** [Creative Commons Attribution-ShareAlike 4.0 International (`CC BY-SA 4.0`)](./LICENSE-DOCS).
- **Código y scripts (`scripts/`):** [Licencia MIT (`MIT`)](./LICENSE-CODE).

*Nota de transparencia:* El diseño conceptual, la arquitectura del método y las decisiones editoriales fueron elaborados por el autor a partir de su práctica investigativa. En la redacción de los scripts auxiliares, la estructuración del repositorio y la generación de la ilustración de cabecera (`assets/tezcatl-hermeneutico-banner.jpg`, bajo dirección conceptual del autor) se empleó asistencia de IA (Antigravity CLI / Gemini / Nano Banana), revisada y validada manualmente.
