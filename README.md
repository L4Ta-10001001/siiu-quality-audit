# SIIU — Hito H3 | Evaluación de calidad en uso

## 1. Información general

| Campo | Descripción |
|---|---|
| Actividad | PAE1.4 — Hito H3 |
| Grupo | 3 |
| Sistema evaluado | Sistema Integrado de Información Universitaria (SIIU) |
| Período de evaluación informado | 2 al 5 de diciembre de 2026 |
| Fecha de entrega | 6 de diciembre de 2026 |
| Rama | `h3-calidad-en-uso` |

### Integrantes

- Cueva César.
- Guerron Emily.
- Herrera Erik.
- Llano Fernanda.

## 2. Descripción del proyecto

El presente repositorio contiene los resultados de la evaluación de calidad en uso del Sistema Integrado de Información Universitaria (SIIU) de la Universidad Central del Ecuador.

La evaluación comprende la identificación de problemas de usabilidad, medición de efectividad y eficiencia, aplicación del cuestionario System Usability Scale (SUS), auditoría de accesibilidad WCAG 2.2, trazabilidad con modelos internacionales de calidad y elaboración de propuestas de rediseño de interfaces.

El trabajo toma como referencia los siguientes estándares y metodologías:

- Diez heurísticas de usabilidad de Jakob Nielsen.
- System Usability Scale (SUS).
- Web Content Accessibility Guidelines (WCAG) 2.2.
- ISO/IEC 25010:2023 — Modelo de calidad del producto.
- ISO/IEC 25019:2023 — Modelo de calidad en uso.

## 3. Objetivos

### Objetivo general

Evaluar la calidad en uso del SIIU mediante técnicas de inspección heurística, evaluación de usabilidad y auditoría de accesibilidad, identificando oportunidades de mejora sustentadas en evidencias y estándares internacionales.

### Objetivos específicos

- Identificar, clasificar y priorizar problemas de usabilidad.
- Calcular indicadores de efectividad, eficiencia y satisfacción.
- Evaluar la accesibilidad mediante Lighthouse y comprobaciones complementarias.
- Relacionar los hallazgos graves con los modelos ISO/IEC 25010:2023 e ISO/IEC 25019:2023.
- Proponer y verificar funcionalmente alternativas de rediseño UX.

## 4. Alcance de la evaluación

Se evaluaron tres tareas académicas críticas desde la perspectiva del estudiante.

| ID | Tarea | Criterio de éxito | Tiempo máximo |
|---|---|---|---:|
| T1 | Consultar calificaciones | Visualizar las calificaciones del período académico correspondiente. | 300 s |
| T2 | Consultar horario académico | Visualizar asignaturas, días, horas y aulas disponibles. | 300 s |
| T3 | Consultar récord académico | Visualizar el historial académico, estados y promedio disponible. | 300 s |

La evaluación comprende las interfaces de inicio de sesión, dashboard, calificaciones, horario y récord académico, considerando escritorio y dispositivos móviles mediante emulación.

Las pruebas se limitaron a operaciones de consulta, sin modificar información del sistema institucional.

## 5. Resultados principales

### 5.1. Evaluación heurística

Se identificaron 15 problemas de usabilidad mediante la inspección de las interfaces.

| Severidad inicial | Cantidad | Porcentaje |
|---|---:|---:|
| Cosmético | 1 | 6,67 % |
| Menor | 9 | 60,00 % |
| Grave | 5 | 33,33 % |
| Catastrófico | 0 | 0,00 % |
| **Total** | **15** | **100 %** |

Los principales problemas se relacionan con la visibilidad del estado del sistema, comprensión de la información, navegación, búsqueda de registros y accesibilidad.

### 5.2. Prueba piloto de usabilidad

| Tarea | Tiempo | Resultado |
|---|---:|---|
| T1 — Calificaciones | 11,84 s | Completada |
| T2 — Horario | 8,68 s | Completada |
| T3 — Récord académico | 6,62 s | Completada |

| Indicador | Resultado |
|---|---:|
| Efectividad | 100 % |
| Tiempo promedio | 9,05 s |
| Puntaje SUS | 82,5/100 |

### 5.3. Resultados complementarios

Como ejercicio complementario de consolidación heurística y procesamiento estadístico se incorporaron los siguientes conjuntos de datos:
| Indicador | Resultado |
|---|---:|
| Perfiles de evaluación heurística | 4 |
| Registros heurísticos | 36 |
| Problemas únicos | 15 |
| Perfiles de usuarios | 5 |
| Intentos de tareas | 15 |
| Tareas completadas | 11 |
| Efectividad | 73,33 % |
| Tiempo promedio | 24,63 s |
| SUS promedio | 70,0/100 |

Los registros complementarios permiten reproducir los procedimientos de consolidación, cálculo de medianas, efectividad, eficiencia y puntuación SUS. Su procedencia y alcance se documentan en el informe final y sus anexos.

### 5.4. Auditoría de accesibilidad

Se analizaron cinco pantallas mediante Lighthouse.

| Pantalla | Puntaje de accesibilidad |
|---|---:|
| Inicio de sesión | 73/100 |
| Dashboard | 88/100 |
| Calificaciones | 88/100 |
| Horario académico | 89/100 |
| Récord académico | 88/100 |
| **Promedio descriptivo** | **85,2/100** |

Adicionalmente, se documentaron 40 comprobaciones de accesibilidad relacionadas con los seis grupos de criterios WCAG 2.2 establecidos en la guía de la práctica:

- Contenido no textual.
- Contraste mínimo.
- Navegación mediante teclado.
- Foco visible y no oculto.
- Tamaño mínimo de objetivos interactivos.
- Identificación de errores, etiquetas e instrucciones.

Los resultados corresponden a las pantallas y elementos inspeccionados; no constituyen una certificación de conformidad integral WCAG 2.2 AA.

## 6. Estructura del repositorio

```text
siiu-quality-audit/
├── README.md
├── .gitignore
├── informe/
│   ├── Informe Word
│   └── Informe PDF
├── scripts/
│   ├── consolidar_heuristica.py
│   ├── metricas_uso.py
│   ├── verificar_entrega.py
│   └── LEEME_original.md
└── docs/
    └── uso/
        ├── alcance.md
        ├── metodologia.md
        ├── hallazgos.csv
        ├── consolidado.md
        ├── tareas.csv
        ├── respuestas_sus.csv
        ├── resultados_tareas.md
        ├── resultados_sus.md
        ├── wcag.md
        ├── trazabilidad.md
        ├── riesgos_privacidad.md
        ├── limitaciones.md
        ├── matriz_requisitos.md
        ├── evaluaciones/
        ├── instrumentos/
        ├── automatizacion/
        ├── evidencias/
        ├── graficos/
        ├── lighthouse/
        ├── wcag/
        ├── redisenio_ux/
        └── h3_complementarios/
```

### Directorios principales

| Directorio | Contenido |
|---|---|
| `informe/` | Informe académico definitivo en Word y PDF. |
| `scripts/` | Scripts originales de procesamiento y verificación. |
| `docs/uso/evaluaciones/` | Registros y hojas de evaluación heurística. |
| `docs/uso/instrumentos/` | Protocolos, instrumentos y registros de usabilidad. |
| `docs/uso/evidencias/` | Capturas anonimizadas e índice de evidencias. |
| `docs/uso/graficos/` | Representaciones gráficas de resultados. |
| `docs/uso/lighthouse/` | Reportes sanitizados de auditoría automática. |
| `docs/uso/wcag/` | Matrices y mediciones de accesibilidad. |
| `docs/uso/redisenio_ux/` | Prototipo interactivo y capturas de rediseño. |
| `docs/uso/h3_complementarios/` | Resultados complementarios, conjuntos de datos, gráficos, evidencias y verificaciones. |

## 7. Reproducción de resultados

### Requisitos

- Python 3.
- Navegador web moderno.
- Git, únicamente para clonar el repositorio.

Los scripts originales de procesamiento no requieren dependencias externas.

### 7.1. Clonar el repositorio

```bash
git clone --branch h3-calidad-en-uso \
  https://github.com/L4Ta-10001001/siiu-quality-audit.git

cd siiu-quality-audit
```

### 7.2. Consolidación heurística

```bash
python scripts/consolidar_heuristica.py docs/uso/hallazgos.csv
```

El script agrupa los problemas mediante identificadores únicos, calcula las medianas de severidad y determina la distribución de hallazgos.

### 7.3. Efectividad y eficiencia

```bash
python scripts/metricas_uso.py tareas docs/uso/tareas.csv
```

Permite obtener el porcentaje de tareas completadas, tiempos promedio y eficiencia temporal.

### 7.4. Cuestionario SUS

```bash
python scripts/metricas_uso.py sus docs/uso/respuestas_sus.csv
```

Calcula los puntajes individuales y el resumen estadístico de las respuestas disponibles.

### 7.5. Reproducción de resultados complementarios

Consolidación heurística:

```bash
python scripts/consolidar_heuristica.py \
  docs/uso/h3_complementarios/datos/hallazgos_SIM_aleatorio.csv
```

Efectividad y eficiencia:

```bash
python scripts/metricas_uso.py tareas \
  docs/uso/h3_complementarios/datos/tareas_SIM_aleatorio.csv
```

Cuestionario SUS:

```bash
python scripts/metricas_uso.py sus \
  docs/uso/h3_complementarios/datos/sus_SIM_aleatorio.csv
```

### 7.6. Verificación general

```bash
python scripts/verificar_entrega.py
```

### 7.7. Verificación del paquete complementario

```bash
python docs/uso/h3_complementarios/resultados_scripts/verificar_resultados_h3.py \
  --base docs/uso/h3_complementarios
```

## 8. Prototipo de rediseño UX

Como resultado de los problemas identificados, se desarrolló un prototipo interactivo mediante HTML, CSS y JavaScript.

El prototipo incorpora cuatro interfaces principales:

- Dashboard académico.
- Consulta de calificaciones.
- Récord académico.
- Horario académico.

Las principales mejoras propuestas son:

- Accesos directos a las tareas críticas.
- Simplificación de la navegación.
- Indicadores de foco visible.
- Estados comprensibles de las calificaciones.
- Búsqueda y filtrado de registros académicos.
- Calendario semanal sin paginación.
- Adaptación a dispositivos móviles.

### Ejecutar el prototipo

Abrir directamente en el navegador:

[`docs/uso/redisenio_ux/SIIU_Prototipo.html`](docs/uso/redisenio_ux/SIIU_Prototipo.html)

En Linux también puede utilizarse:

```bash
xdg-open docs/uso/redisenio_ux/SIIU_Prototipo.html
```

El prototipo funciona localmente, utiliza datos ficticios y no requiere servidor, base de datos ni conexión con el SIIU institucional.

### Interfaces propuestas

**Dashboard académico**

![Dashboard](docs/uso/redisenio_ux/capturas/UX01_dashboard.png)

**Calificaciones**

![Calificaciones](docs/uso/redisenio_ux/capturas/UX02_calificaciones.png)

**Récord académico**

![Récord académico](docs/uso/redisenio_ux/capturas/UX02b_record_academico.png)

**Horario académico**

![Horario académico](docs/uso/redisenio_ux/capturas/UX03_horario.png)

## 9. Trazabilidad con los modelos de calidad

Los hallazgos graves fueron relacionados con las heurísticas de Nielsen, ISO/IEC 25010:2023, ISO/IEC 25019:2023 y WCAG 2.2 cuando corresponde.

Las matrices de trazabilidad permiten identificar:

- Problema detectado.
- Severidad.
- Característica de calidad afectada.
- Impacto sobre la experiencia del usuario.
- Evidencia correspondiente.
- Propuesta de mejora.

Documento de referencia: [`docs/uso/trazabilidad.md`](docs/uso/trazabilidad.md).

## 10. Entregables

| Entregable | Ubicación |
|---|---|
| Informe académico definitivo | [`informe/`](informe/) |
| Evaluación heurística | [`docs/uso/evaluaciones/`](docs/uso/evaluaciones/) |
| Resultados de usabilidad y SUS | [`docs/uso/`](docs/uso/) |
| Auditoría Lighthouse | [`docs/uso/lighthouse/`](docs/uso/lighthouse/) |
| Auditoría WCAG 2.2 | [`docs/uso/wcag/`](docs/uso/wcag/) |
| Trazabilidad ISO | [`docs/uso/trazabilidad.md`](docs/uso/trazabilidad.md) |
| Prototipo UX | [`docs/uso/redisenio_ux/`](docs/uso/redisenio_ux/) |
| Evidencias | [`docs/uso/evidencias/`](docs/uso/evidencias/) |
| Resultados complementarios | [`docs/uso/h3_complementarios/`](docs/uso/h3_complementarios/) |
| Scripts de procesamiento | [`scripts/`](scripts/) |

## 11. Ética, limitaciones y uso de inteligencia artificial

La evaluación se desarrolló sobre funcionalidades de consulta del sistema institucional, evitando operaciones que pudieran afectar su funcionamiento.

Las evidencias destinadas a la entrega deben encontrarse anonimizadas. Los resultados, registros complementarios, limitaciones metodológicas y modalidad académica informada se describen en el informe definitivo.

Se utilizaron herramientas de inteligencia artificial como apoyo en la inspección técnica, procesamiento de resultados, organización de evidencias, documentación y desarrollo del prototipo UX.

Las propuestas de rediseño no representan modificaciones efectuadas sobre el sistema institucional.

## 12. Referencias

- [Heurísticas de usabilidad de Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [WCAG 2.2 — World Wide Web Consortium](https://www.w3.org/TR/WCAG22/)
- [ISO/IEC 25010:2023 — Product quality model](https://www.iso.org/standard/78176.html)
- [ISO/IEC 25019:2023 — Quality-in-use model](https://www.iso.org/standard/78177.html)
- [Google Lighthouse](https://developer.chrome.com/docs/lighthouse/)
- [Sistema Integrado](https://academico.uce.edu.ec/aplicacion/academico/generalidades/login.jsp)
