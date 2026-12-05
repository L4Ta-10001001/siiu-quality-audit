from pathlib import Path
import csv, subprocess, sys
root=Path(__file__).resolve().parents[1]
u=root/'docs/uso'
for f,cols in {'hallazgos.csv':'evaluador,problema_id,heuristica,ubicacion,descripcion,severidad','tareas.csv':'participante,tarea,completada,tiempo_s','respuestas_sus.csv':'participante,p1,p2,p3,p4,p5,p6,p7,p8,p9,p10'}.items():
    with (u/f).open(encoding='utf-8') as fh:
        r=csv.DictReader(fh); assert r.fieldnames==cols.split(','),f
        print(f, len(list(r)), 'registros')
for args in [['consolidar_heuristica.py','docs/uso/hallazgos.csv'],['metricas_uso.py','tareas','docs/uso/tareas.csv'],['metricas_uso.py','sus','docs/uso/respuestas_sus.csv']]:
    subprocess.run([sys.executable,str(root/'scripts'/args[0]),*args[1:]],cwd=root,check=True,stdout=subprocess.DEVNULL)
for name in ['consolidado.md','resultados_tareas.md','resultados_sus.md','wcag.md','trazabilidad.md','redisenio_ux/SIIU_Prototipo.html']:
    assert (u/name).is_file(),name
print('Archivos y scripts verificados. No implica cumplimiento total de la rúbrica.')
