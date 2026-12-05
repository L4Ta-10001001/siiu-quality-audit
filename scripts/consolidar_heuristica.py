"""Consolida una evaluación heurística (Nielsen) hecha por varios evaluadores.
Control de Calidad de Software, Semana 4.

Entrada: CSV con columnas  evaluador,problema_id,heuristica,ubicacion,descripcion,severidad
  - problema_id: el MISMO id cuando dos evaluadores reportan el mismo problema
    (lo asigna el equipo en la reunión de consolidación).
  - heuristica: H1..H10
  - severidad: 0 (no es problema) a 4 (catástrofe), escala de Nielsen.
Uso:
  python consolidar_heuristica.py hallazgos.csv
"""
import csv
import statistics
import sys
from collections import defaultdict, Counter

NOMBRES = {
    "H1": "Visibilidad del estado del sistema",
    "H2": "Relación entre el sistema y el mundo real",
    "H3": "Control y libertad del usuario",
    "H4": "Consistencia y estándares",
    "H5": "Prevención de errores",
    "H6": "Reconocer antes que recordar",
    "H7": "Flexibilidad y eficiencia de uso",
    "H8": "Diseño estético y minimalista",
    "H9": "Ayudar a reconocer, diagnosticar y recuperarse de errores",
    "H10": "Ayuda y documentación",
}


def main(ruta):
    filas = list(csv.DictReader(open(ruta, encoding="utf-8")))
    evaluadores = sorted({f["evaluador"] for f in filas})
    por_problema = defaultdict(list)
    for f in filas:
        por_problema[f["problema_id"]].append(f)

    consolidados = []
    for pid, regs in por_problema.items():
        sev = statistics.median(int(r["severidad"]) for r in regs)
        heur = Counter(r["heuristica"] for r in regs).most_common(1)[0][0]
        consolidados.append((sev, len({r["evaluador"] for r in regs}), pid, heur, regs[0]["ubicacion"], regs[0]["descripcion"]))
    consolidados.sort(key=lambda x: (-x[0], -x[1], x[2]))

    print(f"Evaluadores: {len(evaluadores)}  ·  Reportes individuales: {len(filas)}  ·  Problemas únicos: {len(consolidados)}\n")
    print("| ID | Heurística | Ubicación | Descripción | Severidad (mediana) | Evaluadores que lo hallaron |")
    print("|---|---|---|---|---|---|")
    for sev, n, pid, heur, ubic, desc in consolidados:
        print(f"| {pid} | {heur} | {ubic} | {desc} | {sev:g} | {n}/{len(evaluadores)} |")

    print("\n**Problemas por heurística**\n\n| Heurística | Problemas | Graves (severidad ≥ 3) |\n|---|---|---|")
    conteo = Counter(c[3] for c in consolidados)
    graves = Counter(c[3] for c in consolidados if c[0] >= 3)
    for h in sorted(conteo, key=lambda h: -conteo[h]):
        print(f"| {h} – {NOMBRES.get(h, '?')} | {conteo[h]} | {graves.get(h, 0)} |")

    print("\n**Aporte de cada evaluador** (proporción de los problemas únicos que encontró)\n")
    print("| Evaluador | Problemas encontrados | % del total |\n|---|---|---|")
    for e in evaluadores:
        k = len({f["problema_id"] for f in filas if f["evaluador"] == e})
        print(f"| {e} | {k} | {k / len(consolidados) * 100:.0f} % |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
