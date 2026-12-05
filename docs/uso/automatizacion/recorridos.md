# Recorridos automatizados — evaluador AI01

## 1. Protocolo

- Punto de partida: dashboard autenticado, menú `Reportes grado` colapsado.
- Navegación: solo clics de la interfaz y botón **Regresar**; no se abrieron URLs internas.
- Medición: tiempo de pared desde el primer clic hasta que el contenido final quedó visible.
- Repeticiones: 2 por tarea.
- El tiempo incluye la latencia de Chrome DevTools MCP y las esperas explícitas; por eso no es comparable con el tiempo humano.
- La sesión fue iniciada manualmente por el estudiante. AI01 no introdujo credenciales.

## 2. Resumen

| Tarea | Runs | Media (s) | Mín. (s) | Máx. (s) | Desv. (s) | Clics/run | Pantallas | Éxito |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T1 Calificaciones del período vigente | 2 | 6,923 | 6,625 | 7,221 | 0,421 | 4 | 4 | 100 % |
| T2 Horario de matrícula vigente | 2 | 5,400 | 5,352 | 5,448 | 0,068 | 5 | 3 | 100 % |
| T3 Récord académico | 2 | 5,444 | 5,433 | 5,455 | 0,016 | 3 | 3 | 100 % |

Los datos por recorrido están en `recorridos.csv` (incluye pantalla inicial/final, interacciones adicionales y dificultades); el desglose por paso, en `tiempos_pasos.csv`; el resumen machine-readable, en `metricas_agente.csv`. La suma de los pasos es ligeramente menor que la duración de pared porque el cronómetro incluye el overhead de las herramientas y la espera final hasta que el contenido queda visible, que no se asigna a un paso concreto.

## 3. T1 — Calificaciones del período vigente

**Ruta:** Reportes grado → Estudiantes → Historial académico → fila `SISTEMAS DE INFORMACION (R)` → Calificaciones → `Ver calificaciones` del período 2026-2027 (octavo semestre).

| Run | Duración (s) | Clics | Pantallas | Resultado |
|---|---:|---:|---:|---|
| AI01-T1-R1 | 7,221 | 4 | 4 | Tabla de 6 asignaturas × 15 columnas |
| AI01-T1-R2 | 6,625 | 4 | 4 | Tabla de 6 asignaturas × 15 columnas |

- Las 6 filas aparecieron con estado `MATRICULADO` y las columnas de notas vacías, sin mensaje de “no publicado”.
- La tabla final no mostró fallos de contraste medidos.
- La lista previa de períodos sí mostró 10 enlaces `Ver calificaciones` de 12,8 px y contraste 3,12:1.
- Evidencia: `evidencias/capturas_anonimizadas/t1_calificaciones_tabla.png`.

## 4. T2 — Horario de matrícula vigente

**Ruta:** Reportes grado → Estudiantes → Horario matrícula vigente → seleccionar `SISTEMAS DE INFORMACION (R)` → Buscar.

| Run | Duración (s) | Clics | Pantallas | Resultado |
|---|---:|---:|---:|---|
| AI01-T2-R1 | 5,352 | 5 | 3 | Grilla de 10 asignaturas |
| AI01-T2-R2 | 5,448 | 5 | 3 | Grilla de 10 asignaturas |

- Al abrir el reporte, el selector vuelve a `SELECCIONE...` y la grilla está vacía; hay que elegir carrera y pulsar **Buscar**.
- La grilla contiene `AULA: null` en una celda y el encabezado `Miercóles`.
- El intento sin carrera produjo el mensaje `Seleccione una Carrera para continuar.` en un banner global, sin `role=alert`, `aria-live`, `aria-describedby` ni `aria-invalid`; el foco permaneció en **Buscar**.
- Evidencias: `t2_horario_tabla.png` y `t2_mensaje_validacion.png`.

## 5. T3 — Récord académico

**Ruta:** Reportes grado → Estudiantes → Historial académico → fila `SISTEMAS DE INFORMACION (R)` → Récord académico.

| Run | Duración (s) | Clics | Pantallas | Resultado |
|---|---:|---:|---:|---|
| AI01-T3-R1 | 5,433 | 3 | 3 | Récord con paginador `1-35 de 49` y promedio 15,49 |
| AI01-T3-R2 | 5,455 | 3 | 3 | Récord con paginador `1-35 de 49` y promedio 15,49 |

- El récord tiene 49 registros paginados de 35 en 35, sin búsqueda ni filtros visibles.
- No se capturaron filas con notas individuales; solo cabecera, paginador y promedio.
- Evidencias: `t3_cabecera_tabla.png` y `t3_paginacion_promedio.png`.

## 6. Comparación con P01

| Tarea | P01 (s) | AI01 media (s) | Diferencia relativa |
|---|---:|---:|---:|
| T1 | 11,84 | 6,923 | −41,5 % |
| T2 | 8,68 | 5,400 | −37,8 % |
| T3 | 6,62 | 5,444 | −17,8 % |

La diferencia **no** se interpreta como mejora de usabilidad: AI01 conocía la ruta, no leyó el contenido y el tiempo incluye latencia de herramientas. Se reporta para dejar explícito que las dos fuentes no son intercambiables.

## 7. Limitaciones

- Los clics se contaron como activaciones intencionales; no se registró el movimiento del puntero ni el tiempo de decisión.
- Las esperas de red del SIIU varían; dos runs no permiten estimar una distribución.
- T2 tuvo que seleccionar carrera en cada run porque el reporte no conserva la selección.
- La URL retenida por la aplicación no siempre coincide con el contenido (Ajax/PrimeFaces). El contenido se verificó por texto visible, no por URL.
- No se probaron condiciones de red lenta, concurrencia ni sesión expirada.
