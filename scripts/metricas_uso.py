"""Métricas de calidad en uso – Control de Calidad de Software, Semana 4.

Subcomandos:
  sus     Calcula el System Usability Scale (Brooke, 1996) desde un CSV:
          participante,p1,p2,...,p10   (respuestas de 1 a 5)
  tareas  Calcula efectividad, tiempo medio y eficiencia temporal (ISO 9241-11)
          desde un CSV: participante,tarea,completada(1/0),tiempo_s

Uso:
  python metricas_uso.py sus respuestas_sus.csv
  python metricas_uso.py tareas tareas.csv
Los datos deben ser ANÓNIMOS (P01, P02...): no registre nombres de participantes.
"""
import csv
import statistics
import sys
from collections import defaultdict


def puntaje_sus(respuestas):
    if len(respuestas) != 10 or any(r < 1 or r > 5 for r in respuestas):
        raise ValueError("Cada participante debe tener 10 respuestas entre 1 y 5")
    suma = 0
    for i, r in enumerate(respuestas, start=1):
        suma += (r - 1) if i % 2 == 1 else (5 - r)   # ítems impares positivos, pares negativos
    return suma * 2.5


def interpretar(p):
    # Referencia: media aproximada de 68 en estudios previos (Sauro, 2011).
    if p >= 80.3:
        return "muy por encima del promedio (≈ A)"
    if p >= 68:
        return "por encima del promedio"
    if p >= 51:
        return "por debajo del promedio"
    return "muy por debajo del promedio (problemas serios)"


def cmd_sus(ruta):
    filas = list(csv.DictReader(open(ruta, encoding="utf-8")))
    puntajes = []
    print("| Participante | Puntaje SUS |\n|---|---|")
    for f in filas:
        resp = [int(f[f"p{i}"]) for i in range(1, 11)]
        s = puntaje_sus(resp)
        puntajes.append(s)
        print(f"| {f['participante']} | {s:.1f} |")
    media = statistics.mean(puntajes)
    de = statistics.stdev(puntajes) if len(puntajes) > 1 else 0.0
    print(f"\nParticipantes: {len(puntajes)}  ·  Media SUS: {media:.1f}  ·  Desv. estándar: {de:.1f}")
    print(f"Interpretación de la media: {interpretar(media)}")
    if len(puntajes) < 5:
        print("Advertencia: con menos de 5 participantes la estimación es muy imprecisa.")


def cmd_tareas(ruta):
    datos = defaultdict(list)
    for f in csv.DictReader(open(ruta, encoding="utf-8")):
        datos[f["tarea"]].append((int(f["completada"]), float(f["tiempo_s"])))
    print("| Tarea | Intentos | Efectividad (%) | Tiempo medio (s) | Eficiencia temporal (% por min) |")
    print("|---|---|---|---|---|")
    for tarea, regs in sorted(datos.items()):
        n = len(regs)
        efect = sum(c for c, _ in regs) / n * 100
        tiempo = statistics.mean(t for _, t in regs)
        eficiencia = efect / (tiempo / 60)
        print(f"| {tarea} | {n} | {efect:.0f} | {tiempo:.0f} | {eficiencia:.1f} |")
    print("\nEfectividad = tareas completadas / intentos × 100.  Eficiencia temporal = efectividad / tiempo medio (min).")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("sus", "tareas"):
        sys.exit(__doc__)
    {"sus": cmd_sus, "tareas": cmd_tareas}[sys.argv[1]](sys.argv[2])
