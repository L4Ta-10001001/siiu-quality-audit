# SIIU — Prototipo UX (Hito H3)

Propuesta académica de rediseño. No es un sistema oficial ni se conecta al SIIU. Los datos, horarios, códigos, aulas y calificaciones son ilustrativos; no contiene datos personales reales.

## Uso
Abrir `SIIU_Prototipo.html` en Chrome, Chromium, Brave o Firefox. No requiere servidor, instalación, conexión a Internet ni credenciales. Navegar desde los accesos rápidos o el menú. La versión móvil presenta el horario como lista por días.

## Evidencias para el informe

| Sección del informe | Archivo | Propósito |
|---|---|---|
| 10.1 / Wireframe 01 | capturas/UX01_dashboard.png | Dashboard con accesos directos y navegación persistente. |
| 10.2 / Wireframe 02 | capturas/UX02_calificaciones.png | Estados de publicación, búsqueda, filtros y ponderaciones. |
| 10.2 / Complemento | capturas/UX02b_record_academico.png | Historial, promedio ilustrativo y filtros. |
| 10.3 / Wireframe 03 | capturas/UX03_horario.png | Horario semanal sin paginación, aulas y estados comprensibles. |
| Complemento móvil | capturas/UX04_movil_dashboard.png | Dashboard adaptado a 400 px CSS. |
| Complemento móvil | capturas/UX05_movil_horario.png | Horario como lista por días. |
| Complemento móvil | capturas/UX06_movil_calificaciones.png | Calificaciones reorganizadas para pantallas estrechas. |

## Trazabilidad y verificación

| Rediseño | Hallazgos | Solución | Verificación en prototipo / meta pendiente |
|---|---|---|---|
| Dashboard | UP-07, UP-12, UP-13, UP-14 | Accesos directos, menú semántico, foco visible y navegación por fragmentos | Un acceso desde inicio por tarea; retroceso y avance comprobados en una secuencia. Meta futura: cero ERR_CACHE_MISS en diez recorridos y reducción del 30 % en tiempo humano de T1 (8,29 s o menos bajo condiciones comparables). |
| Calificaciones y récord | UP-01, UP-02, UP-08, UP-10, UP-11 | Estado explícito ficticio, leyenda de ponderaciones, filtros, promedio claramente identificado, sin datos identificativos | Seis estados visibles, búsqueda y filtros funcionales, estado vacío y limpieza comprobados. La comprensión por participantes y la conformidad de contraste requieren validación adicional. |
| Horario | UP-03, UP-04, UP-05, UP-06, UP-09 | Semana sin paginación, lista por días, programa único preseleccionado, valores ausentes explicados, acción de impresión | Once bloques ilustrativos y una actividad sin horario confirmado; cambio de vista funcional. La ruta de selección inválida no existe en esta demostración de un solo programa; la validación de múltiples programas queda fuera del alcance. |

## Alcance de las pruebas técnicas
Se cargó el HTML en un Chromium automatizado (documento local suministrado directamente al navegador, sin solicitudes al SIIU). Se verificaron navegación por enlaces, búsqueda sin acentos, filtros por estado y período, estado vacío, limpieza, vista semanal/lista, retroceso y avance, invocación de la función de impresión, activación de enlaces y menú móvil mediante teclado y ausencia de desbordamiento horizontal en las pantallas móviles verificadas. No se detectaron errores JavaScript en los recorridos ejecutados. No se realizó una nueva auditoría Lighthouse completa ni una prueba humana cronometrada sobre el prototipo. La acción de impresión invoca el diálogo nativo; guardar el PDF depende del navegador.

El prototipo solo demuestra mejoras de interfaz. No prueba cambios en el backend, autenticación, autorización, privacidad real ni conformidad integral WCAG 2.2 AA. Las metas del informe son propuestas, no mediciones de impacto obtenidas.
