# Alcance de la auditoría

## 1. Sistema y contexto

| Campo | Valor |
|---|---|
| Sistema | Sistema Integrado de Información Universitaria (SIIU) |
| Módulo | Académico |
| URL | `https://academico.uce.edu.ec/` |
| Tipo de instancia | Producción |
| Rol evaluado | Estudiante |
| Fecha | 2026-12-02 |
| Navegador | Chrome estable, controlado por Chrome DevTools MCP |
| Viewports | 1920 × 1080 (escritorio) y 400 × 767 (vista estrecha) |
| Herramienta automática | Lighthouse 13.6.0, modo `snapshot`, dispositivo desktop |
| Evaluador heurístico | AI01 (agente) |
| Participante humano | P01 (estudiante usuario habitual) |

## 2. Tareas críticas

Las tareas se redactaron desde la intención del usuario, sin indicar clics ni nombres de controles.

| ID | Consigna para el participante | Criterio de éxito observable | Tiempo máximo |
|---|---|---|---|
| T1 | «Consulta las calificaciones de tu período académico vigente (2026-2027) para la carrera de Sistemas de Información.» | Llegar al reporte de calificaciones del período 2026-2027 y ver la tabla de asignaturas. La ausencia de notas publicadas se registra como hallazgo, no como fallo de la tarea. | 300 s |
| T2 | «Consulta tu horario de matrícula vigente para la carrera de Sistemas de Información.» | Ver la grilla semanal con al menos una asignatura, paralelo y aula. | 300 s |
| T3 | «Consulta tu récord académico de la carrera de Sistemas de Información e identifica el promedio general.» | Ver la tabla del récord y localizar el promedio general. | 300 s |

**Nota sobre T1:** el criterio de éxito mide el acceso al reporte, no la existencia de calificaciones. En la ejecución, las seis asignaturas aparecieron con columnas de notas vacías y estado `MATRICULADO`; eso es un hallazgo de visibilidad del estado (UP-01), no un fallo de navegación.

## 3. Rutas confirmadas

- **T1:** Dashboard → Reportes grado → Estudiantes → Historial académico → fila `SISTEMAS DE INFORMACION (R)` → Calificaciones → `Ver calificaciones` del período 2026-2027 (OCTAVO).
- **T2:** Dashboard → Reportes grado → Estudiantes → Horario matrícula vigente → seleccionar `SISTEMAS DE INFORMACION (R)` → Buscar.
- **T3:** Dashboard → Reportes grado → Estudiantes → Historial académico → fila `SISTEMAS DE INFORMACION (R)` → Récord académico.

## 4. Incluido

- Evaluación heurística de Nielsen sobre dashboard, T1, T2 y T3.
- Dos recorridos automatizados por tarea, desde el dashboard autenticado.
- Medición de clics, pantallas y tiempo de pared del agente.
- Conservación de los datos humanos de tareas y SUS proporcionados por el estudiante.
- Lighthouse de accesibilidad en LOGIN, DASHBOARD, T1, T2 y T3.
- Verificación manual de los criterios WCAG solicitados: 1.1.1, 1.4.3, 2.1.1, 2.4.7/2.4.11, 2.5.8 y 3.3.1/3.3.2, más criterios de contexto (2.4.2, 3.1.1, 2.4.4, 4.1.2).
- Comparación escritorio vs. viewport estrecho.
- Trazabilidad con ISO/IEC 25010:2023 e ISO/IEC 25019:2023.

## 5. Excluido

- Pruebas de carga, estrés, seguridad ofensiva, inyección o escaneo de puertos.
- Modificación de datos, generación de trámites o matrículas.
- Prueba de roles distintos al estudiante.
- Búsqueda de terceros o acceso a datos de otras personas.
- Lectura o almacenamiento de cookies, tokens CSRF, sesiones o credenciales.
- Envío de formularios de login o de trámites.
- Certificación formal de conformidad WCAG 2.2 AA.
- Prueba con lector de pantalla (NVDA/VoiceOver) y prueba con 5+ participantes.
- Navegación directa a URLs internas: se usaron clics de la interfaz y **Regresar**.

## 6. Consideraciones éticas

La sesión fue iniciada manualmente por el estudiante. El agente no introdujo credenciales ni leyó secretos. Las pantallas contenían nombre, cédula y calificaciones; por eso:

- las capturas se recortaron para excluir cabeceras personales y notas individuales;
- los reportes crudos de Lighthouse se separaron en `evidencias/_originales_sensibles/`;
- el ZIP de entrega excluye esa carpeta;
- no se registran nombres de terceros ni datos de otras personas.
