Evaluadores: 1  ·  Reportes individuales: 15  ·  Problemas únicos: 15

| ID | Heurística | Ubicación | Descripción | Severidad (mediana) | Evaluadores que lo hallaron |
|---|---|---|---|---|---|
| UP-01 | H1 | T1 Calificaciones | Las seis asignaturas del período muestran las columnas de notas vacías y el estado MATRICULADO; no hay mensaje que indique no publicado, error o carga. | 3 | 1/1 |
| UP-03 | H1 | T2 Horario | La grilla muestra AULA: null en una celda, valor técnico que parece un error de datos. | 3 | 1/1 |
| UP-08 | H6 | T3 Récord | El récord muestra 49 registros paginados de 35 en 35, sin búsqueda ni filtros por período o asignatura. | 3 | 1/1 |
| UP-10 | H2 | T1 y T3 | El ítem Consultar promedio no lleva a las calificaciones del período sino a una consulta de promedios para candidatos a becas; la etiqueta no anticipa ese alcance. | 3 | 1/1 |
| UP-13 | H4 | Navegación y foco | Los encabezados del menú principal no muestran indicador de foco (outline none); en móvil el foco de teclado recorre opciones fuera de pantalla (x=-272) y la hamburguesa no es enfocable. | 3 | 1/1 |
| UP-02 | H2 | T1 Calificaciones | Encabezados técnicos y abreviados (Clf sum intermedia 10%, Clf form colaborativa 25%) sin leyenda que explique la ponderación. | 2 | 1/1 |
| UP-05 | H5 | T2 Horario | Al abrir el reporte la grilla está vacía y el selector vuelve a SELECCIONE...; hay que elegir carrera y pulsar Buscar aunque el usuario ya esté identificado. | 2 | 1/1 |
| UP-06 | H9 | T2 Horario | Si se busca sin carrera, el aviso Seleccione una Carrera para continuar aparece como banner global sin rol de alerta, aria-live ni asociación con el campo; el foco queda en Buscar. | 2 | 1/1 |
| UP-07 | H7 | T1 Ruta | Para llegar a las calificaciones se necesitan cuatro clics y tres niveles (Reportes grado > Estudiantes > Historial académico > Calificaciones > período), sin acceso directo desde el dashboard. | 2 | 1/1 |
| UP-09 | H8 | T2 Horario | Cada celda mezcla asignatura, paralelo y aula en un párrafo denso, sin separación visual ni encabezado de columna por dato. | 2 | 1/1 |
| UP-11 | H8 | T1 y T3 | Los reportes muestran nombre completo y número de identificación en la cabecera, sin opción de ocultarlos o enmascararlos. | 2 | 1/1 |
| UP-12 | H6 | Menú Reportes grado | Bajo Reportes grado > Estudiantes hay 14 opciones con nombres próximos (Historial académico, Registro matrículas, Consultar promedio), lo que dificulta reconocer la ruta correcta. | 2 | 1/1 |
| UP-14 | H3 | Navegación | El retorno depende del botón Regresar de cada reporte; el historial del navegador produce ERR_CACHE_MISS y pérdida de contexto. | 2 | 1/1 |
| UP-15 | H1 | Carga de reportes | Las transiciones entre reportes muestran esperas de 2-5 s y un modal El sistema está procesando sin progreso ni estado del paso; no se deshabilitan acciones mientras carga. | 2 | 1/1 |
| UP-04 | H2 | T2 Horario | El encabezado dice Miercóles en lugar de Miércoles. | 1 | 1/1 |

**Problemas por heurística**

| Heurística | Problemas | Graves (severidad ≥ 3) |
|---|---|---|
| H1 – Visibilidad del estado del sistema | 3 | 2 |
| H2 – Relación entre el sistema y el mundo real | 3 | 1 |
| H6 – Reconocer antes que recordar | 2 | 1 |
| H8 – Diseño estético y minimalista | 2 | 0 |
| H4 – Consistencia y estándares | 1 | 1 |
| H5 – Prevención de errores | 1 | 0 |
| H9 – Ayudar a reconocer, diagnosticar y recuperarse de errores | 1 | 0 |
| H7 – Flexibilidad y eficiencia de uso | 1 | 0 |
| H3 – Control y libertad del usuario | 1 | 0 |

**Aporte de cada evaluador** (proporción de los problemas únicos que encontró)

| Evaluador | Problemas encontrados | % del total |
|---|---|---|
| AI01 | 15 | 100 % |
