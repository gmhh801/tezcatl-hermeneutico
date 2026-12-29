# Grabaciones de audio (génesis y defensa oral)

Esta carpeta resguarda las notas de voz originales de la **Fase 1 (semilla orgánica)** y, opcionalmente, una cápsula breve de **defensa oral** al cierre de la **Fase 4**.

## Registrar la huella digital (SHA-256)

Para dejar constancia ligera y verificable de la integridad de los audios originales en el historial de Git (sin inflar el repositorio con archivos binarios pesados):

```bash
sha256sum audio/*.m4a audio/*.ogg audio/*.mp3 audio/*.wav audio/*.opus 2>/dev/null > audio/CHECKSUMS.sha256
git add audio/CHECKSUMS.sha256
```

Los archivos de audio quedan guardados localmente en esta carpeta (y respaldados fuera de Git), mientras que `CHECKSUMS.sha256` conserva su huella exacta y fecha dentro del historial de commits.
