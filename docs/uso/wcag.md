# Auditoría WCAG 2.2
Resultados de snapshots Lighthouse 13.6.0 y comprobaciones de interfaz. Los resúmenes reducidos están en lighthouse/.

| Pantalla | Puntaje | Aprobadas | Fallidas |
| --- | --- | --- | --- |
| LOGIN | 73.0 | 7 | 4 |
| DASHBOARD | 88.0 | 22 | 4 |
| T1 | 88.0 | 24 | 4 |
| T2 | 89.0 | 25 | 4 |
| T3 | 88.0 | 24 | 4 |

| Criterio | Resultado | Evidencia |
| --- | --- | --- |
| 1.1.1 (A) | Barrera en login; alternativa en dashboard | imagenes.csv; humano_alt_logo.png |
| 1.4.3 (AA) | No cumple en enlaces y placeholders | contrastes_recalculados.csv |
| 2.1.1 (A) | T1 escritorio completada en prueba técnica; dificultad humana; menú móvil no enfocable | teclado.csv |
| 2.4.7 (AA) | Indicador ausente en algunos elementos | foco.csv; dashboard_foco_menu.png |
| 2.4.11 (AA) | Favorable en elementos observados; no certifica toda la interfaz | foco.csv |
| 2.5.8 (AA) | Controles principales adecuados; iconos pequeños con separación insuficiente reportada | tamanio_objetivos.csv |
| 3.3.1 (A) | Mensajes textuales identifican errores | t2_mensaje_validacion.png |
| 3.3.2 (A) | Etiquetas visibles; instrucciones por revisar; asociación semántica corresponde también a 1.3.1/4.1.2 | matriz_wcag.csv |

Los CSV de wcag/ conservan mediciones de origen; esta síntesis corrige interpretaciones: ausencia de aria-live no demuestra por sí sola fallo de 3.3.1; tamaño requiere considerar excepciones; ausencia de main y salto de encabezado son señales a revisar. No se declara conformidad AA. W3C: https://www.w3.org/TR/WCAG22/.
