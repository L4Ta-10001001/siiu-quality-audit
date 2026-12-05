# SIIU — Hito H3 | Control de Calidad de Software
Equipo: César, Emily, Fernanda y Erik. Auditoría del SIIU (2 dic. 2026).

## Entrega
- `informe/Informe_H3_SIIU.pdf`: informe con figuras integradas.
- `informe/Informe_H3_SIIU.docx`: versión editable.
- `docs/uso/`: matrices, evidencias, resultados, trazabilidad y prototipo HTML.
- `scripts/`: scripts originales del docente.

## Reproducir resultados (Python 3, sin dependencias)
Desde la raíz:
```bash
python scripts/consolidar_heuristica.py docs/uso/hallazgos.csv > docs/uso/consolidado.md
python scripts/metricas_uso.py tareas docs/uso/tareas.csv > docs/uso/resultados_tareas.md
python scripts/metricas_uso.py sus docs/uso/respuestas_sus.csv > docs/uso/resultados_sus.md
python scripts/verificar_entrega.py
```
Abrir `docs/uso/redisenio_ux/SIIU_Prototipo.html` en el navegador. Es un prototipo local con datos ficticios.

## Pendientes reales
El CSV heurístico conserva AI01 como registro técnico; P01 es un piloto individual. No se acreditan cuatro hojas independientes ni cinco participantes externos. Plantillas en `docs/uso/evaluaciones/individuales/` e `instrumentos/`. Véase `docs/uso/limitaciones.md`. La guía autónoma H3 no fue adjuntada. No publicar capturas de terceros ni datos de sesión; revisión manual de privacidad obligatoria.

## Git
Si ya existe repositorio de la materia, copiar estos archivos a su raíz conservando el historial; no crear otro repositorio por defecto. Desde la raíz:
```bash
git status
git switch -c h3-calidad-en-uso
# si la rama ya existe: git switch h3-calidad-en-uso
# revisar los archivos antes de añadirlos
git add README.md .gitignore docs/uso/ scripts/ informe/
git diff --cached --stat
git commit -m "H3: evaluación heurística, SUS y auditoría WCAG (borrador de la práctica 4)"
git push -u origin h3-calidad-en-uso
```
Si no existe repositorio, crear uno privado en GitHub sin README inicial, ejecutar `git init -b main`, crear la rama H3 y añadir `git remote add origin URL_REAL_DEL_REPOSITORIO`. No publicar el informe o riesgo de privacidad de forma pública. Completar enlace y verificar acceso docente. No se ha ejecutado el push.
