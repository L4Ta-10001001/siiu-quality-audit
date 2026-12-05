# Reportes Lighthouse

## 1. Contenido

| Pantalla | Archivo | Puntaje |
|---|---|---:|
| LOGIN | `reportes_sanitizados/login/sanitized.json` | 73 |
| DASHBOARD | `reportes_sanitizados/dashboard/sanitized.json` | 88 |
| T1 | `reportes_sanitizados/t1/sanitized.json` | 88 |
| T2 | `reportes_sanitizados/t2/sanitized.json` | 89 |
| T3 | `reportes_sanitizados/t3/sanitized.json` | 88 |

Resumen: `resumen_lighthouse.csv` (puntaje, conteos, fecha/hora UTC, versión, navegador, resolución y modo). Fallos por pantalla: `hallazgos_lighthouse.csv` (incluye recomendación por auditoría).

## 2. Método

- Lighthouse 13.6.0, categoría Accessibility, modo `snapshot`, dispositivo desktop, resolución de auditoría 1350×940.
- Navegador: Chrome 158.0.0.0 sobre Linux x86_64.
- Fecha/hora UTC por pantalla: LOGIN 2026-12-02T23:27:28.595Z; T1 23:41:34.128Z; T3 23:42:13.116Z; T2 23:43:25.551Z; DASHBOARD 23:49:28.877Z.
- Se verificó el **contenido visible** antes de cada auditoría, no solo la URL.
- La aplicación conserva URLs anteriores por Ajax/PrimeFaces; por eso T1, T2 y T3 tienen rutas que no coinciden exactamente con la pantalla auditada. La observación está registrada en `resumen_lighthouse.csv`.
- Los puntajes no certifican conformidad WCAG 2.2 AA.

## 3. Sanitización

Los reportes sanitizados eliminan:

- capturas de pantalla;
- fragments HTML y snippets con texto visible;
- etiquetas y nombres de nodos;
- datos personales.

Conservan:

- puntaje y conteos;
- `audit_id`, título y referencia WCAG;
- selectores CSS sin texto;
- metadatos de versión y viewport.

El script usado es `scripts/sanitize_lighthouse.py`.

## 4. Originales sensibles

Los reportes crudos están en `../evidencias/_originales_sensibles/lighthouse/`. Pueden contener fragmentos del DOM con información personal. **No se incluyen en el ZIP** y no deben publicarse.

## 5. Limitaciones

- Modo `snapshot`: no mide carga, red ni interacción.
- Viewport de auditoría 1350×940 (el emulado para la sesión era 1920×1080).
- Una ejecución por pantalla.
- No se auditó el estado de error de T2 ni la lista de períodos de T1.
- Los fallos de `link-name` corresponden al enlace icon-only de las migas.
