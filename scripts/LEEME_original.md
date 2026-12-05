# Práctica 4 – Scripts de calidad en uso

Requisito: Python 3.10 o superior (solo biblioteca estándar; no hay que instalar nada).

```bash
# Parte C – consolidar la evaluación heurística
python consolidar_heuristica.py ejemplos/hallazgos.csv

# Parte D – métricas de la prueba con usuarios
python metricas_uso.py tareas ejemplos/tareas.csv
python metricas_uso.py sus ejemplos/respuestas_sus.csv
```

| Archivo | Columnas |
|---|---|
| `hallazgos.csv` | `evaluador,problema_id,heuristica,ubicacion,descripcion,severidad` |
| `tareas.csv` | `participante,tarea,completada,tiempo_s` (completada = 1 o 0) |
| `respuestas_sus.csv` | `participante,p1,...,p10` (respuestas de 1 a 5) |

Con los CSV de ejemplo se obtienen los resultados esperados de la guía: 6 problemas únicos; T1 80 %, 129 s; SUS medio 67,5.
Usen solo códigos (P01, E1…), nunca nombres de personas.
