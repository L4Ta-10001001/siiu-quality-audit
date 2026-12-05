# Comparativa escritorio vs. vista estrecha (400 × 767)

## 1. Método

- Escritorio: viewport 1920 × 1080.
- Vista estrecha: emulación CSS 400 × 767 (sin dispositivo físico, sin toque real).
- Se midieron `scrollWidth`, altura del documento, posición y tamaño de tablas, formularios, menú y objetivos.
- Se recorrieron los controles con Tab y se comprobó `elementFromPoint` para detectar contenido que cubriera el foco.
- `overflowX = false` significa que la **página** no desborda horizontalmente; no significa que el contenido sea legible.

## 2. Resultados por pantalla

| Pantalla | Escritorio 1920×1080 | 400×767 | Hallazgo principal |
|---|---|---|---|
| LOGIN | Formulario y = 408; inputs 379,2×54; botón 379,2×44; ojo 15×37,5; 3 enfocables, 0 cubiertos | Formulario y = 1094 (249×264); `docH = 769`; `maxScroll = 2`; `INGRESAR` visible es un `div` 179,5×40 con `onclick`; al pulsarlo el formulario pasa a y = 502; Tab hace scroll interno y lo revela; 3 enfocables, 0 cubiertos | **El formulario no forma parte del scroll de la página y el control visible no es semántico**; no es inalcanzable en absoluto, pero el acceso depende de un `div` y de un scroll interno |
| DASHBOARD | Menú lateral visible; H3 264×44,8; ítems 242×42,6 (gap 1); logout 27×19; redes 36,5×17 (gap 0); 15 enfocables | Panel en x = −280; H3 en x = −272; hamburguesa 39×39 no enfocable; 15 enfocables, 0 cubiertos, 6 fuera del viewport; redes 20×17 (gap 0) | **Foco de teclado en contenido fuera de pantalla**; hamburguesa sin semántica ni teclado |
| T1 Calificaciones | Tabla 1868×175 (6×15); enlaces `Ver calificaciones` 98,9×15 (gap 76); Regresar 88,6×35 (gap 186,9); migas 16×16 (gap 28,8); redes 36,5×17 (gap 0); 10 enfocables | Tabla 349×1449; `docH = 2006`; migas 290,2×30 (gap 28,8); Regresar 88,6×35 (gap 186,9); 8 enfocables, 0 cubiertos y 0 fuera del viewport; redes 19×17 (gap 0) | La tabla se comprime; 15 columnas en 349 px exigen scroll horizontal interno y dificultan la lectura |
| T2 Horario | Tabla 1868×343 (11 filas); select 311,7×19 (gap 75,8); botones 35 px de alto (gap 10); paginación 29,3×29,3; redes 36,5×17 (gap 0); 13 enfocables | Tabla 349×1738; `docH = 2252`; select 351×19 (gap 75,8); botones 35 px; paginación 29,3×29,3; redes 17,4×9 (gap 0); 14 enfocables, 0 cubiertos y 0 fuera del viewport | El select conserva 19 px de alto y la tabla se apila en 1738 px; los iconos sociales se reducen a 9 px |
| T3 Récord | Tabla de 49 registros paginados (35 por página); paginación 29,3×29,3 (gap 82,8); Regresar 88,6×35 (gap 781,3); redes 36,5×17 (gap 0); 9 enfocables | Tabla 349×3848; `docH = 4445`; paginación 29,3×29,3 (gaps 38,7/82,8); Regresar 88,6×35 (gap 38,7); redes 19×14 (gap 0); 9 enfocables, 0 cubiertos y 0 fuera del viewport | La tabla se comprime sin desbordar, pero genera una página de 4445 px de alto |

## 3. Desbordamiento horizontal

| Pantalla | `scrollWidth` 1920 | `scrollWidth` 400 | ¿Overflow de página? |
|---|---:|---:|---|
| LOGIN | 1920 | 385 | No |
| DASHBOARD | 1920 | 400 | No |
| T1 | 1920 | 385 | No (scroll interno de tabla) |
| T2 | 1920 | 385 | No |
| T3 | 1905 | 385 | No |

La ausencia de overflow de página es engañosa en T1: el contenedor de la tabla tiene `overflow-x: auto` y la tabla se comprime a 349 px, por lo que el usuario debe desplazarse dentro de la tabla para ver las 15 columnas.

## 4. Objetivos táctiles y excepción de espaciado (2.5.8)

| Pantalla | Escritorio | 400×767 | Lectura |
|---|---|---|---|
| LOGIN | Ojo 15×37,5 pegado al campo; inputs y botón grandes | Ojo 15×37,5; formulario oculto tras el `div INGRESAR`; inputs 248,9×54; botón 248,9×44 | **Ojo: no cumple** (sin separación de 24 px). Inputs y botón cumplen por tamaño |
| DASHBOARD | Logout 27×19 aislado (cumple por espaciado); redes 32–36×17 con gap 0 | Logout 27×19; redes 20×17 con gap 0 | **Redes: no cumple**. Logout cumple por la excepción de espaciado |
| T1 | `Ver calificaciones` 98,9×15 con gap 76 (cumple por espaciado); migas 16×16 con gap 28,8 (cumple); Regresar 88,6×35 y paginación 29,3×29,3 cumplen | Redes 19×17 con gap 0; migas 16×16 con gap 28,8; Regresar 88,6×35 | **Redes: no cumple**. Los enlaces pequeños y las migas cumplen por espaciado |
| T2 | Select 311,7×19 con gap 75,8 (cumple por espaciado); botones 35 px; paginación 29,3×29,3; redes 36,5×17 con gap 0 | Select 351×19 con gap 75,8 (cumple); botones 35 px; redes 17,4×9 con gap 0 | **Redes: no cumple**. El select no falla por la excepción de espaciado |
| T3 | Redes 36,5×17 con gap 0; paginación 29,3×29,3; Regresar 88,6×35; migas 16×16 con gap 28,8 | Redes 19×14 con gap 0; paginación 29,3×29,3; Regresar 88,6×35 | **Redes: no cumple**. Paginación y Regresar cumplen por tamaño |

Ninguno de los objetivos pequeños se agranda en la vista estrecha; varios se reducen. La excepción de espaciado evita contar como fallos los enlaces de 15 px, las migas, el select y el logout, pero **no** salva el ojo del login ni los iconos sociales.

## 5. Foco y teclado

- **LOGIN:** los tres controles enfocables (usuario, contraseña, Ingresar) muestran un borde `solid 1px rgb(16,56,87)` y no usan `outline`. En móvil, Tab desplaza el contenedor `.body` y revela el formulario; 0 controles quedan cubiertos.
- **DASHBOARD:** los H3 del menú no muestran indicador; los ítems del submenú usan `dotted 1px`; los botones usan sombra. En móvil, el panel cerrado sigue en el orden de tabulación y 6 controles quedan fuera del viewport.
- **T1/T2/T3:** las migas no muestran indicador; los botones PrimeFaces usan sombra azul de 2,56 px y la paginación habilitada de 3,2 px. La paginación deshabilitada tiene `tabindex=-1` y no es enfocable. **No se observaron overlays que oculten el foco (2.4.11 cumple en lo medido).**
- **T1** se completó solo con teclado. En T2/T3 se recorrieron los enfocables y se activó la paginación, pero no se completó toda la tarea solo con teclado: queda como parcial.

## 6. Lectura

- **LOGIN móvil:** el fallo más grave de layout. El documento termina antes de que el formulario sea alcanzable con el scroll de la página; el `div INGRESAR` lo abre y Tab lo revela con scroll interno, pero el control visible no es un botón y el formulario queda fuera del flujo desplazable.
- **DASHBOARD móvil:** mantiene el menú fuera de pantalla pero enfocable; un usuario de teclado puede quedar atrapado en opciones invisibles. La hamburguesa no se puede activar con teclado.
- **T1/T2/T3:** no desbordan la página, pero responden apilando o comprimiendo tablas. En T1, 15 columnas en 349 px son prácticamente ilegibles sin scroll horizontal interno. En T3, la página alcanza 4445 px de alto.
- **No se probó un dispositivo real**, ni zoom, ni orientación horizontal, ni lector de pantalla móvil. Los resultados son de emulación CSS.

## 7. Recomendaciones específicas para móvil

1. Corregir el layout del login para que el formulario fluya en el documento y pueda scrollearse; convertir `INGRESAR` en un `<button>` con `aria-expanded` y estado visible.
2. Convertir la hamburguesa en un `<button>` con `aria-expanded`, `aria-controls` y manejo de Enter/Espacio; ocultar del orden de tabulación el panel cerrado (`inert`/`visibility`).
3. Aumentar a ≥24×24 px el ojo y los iconos sociales, o separarlos al menos 24 px; el logout, el select y las migas ya se benefician de la excepción de espaciado.
4. En T1, permitir scroll horizontal visible con encabezados fijos o una vista de tarjetas por asignatura; no comprimir 15 columnas en 349 px.
5. En T2/T3, evitar tablas de miles de píxeles de alto; usar paginación o filtros también en móvil.
6. Repetir la comparación en un dispositivo real y con lector de pantalla antes de declarar mejoras.
