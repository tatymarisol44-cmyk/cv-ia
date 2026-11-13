REVISIÓN COMPLETADA — landing de CV IA con Taste 2.5.1.

## Resultado actual — 12 de noviembre de 2026

Se revisó la landing split blanco/azul, conservando el estudio en `/studio`,
los datos sintéticos y las capacidades reales del producto. El inventario, las
tres direcciones consideradas y la elección están en `LANDING_BRIEF.md`.

**Gate Taste: PASS, ronda 3/3, cero fallos abiertos.** El checker crudo
`consistency.mjs` registra dos reglas como FAIL, que el gate acepta mediante
excepciones justificadas: `container-edges` por el `div#root` requerido por
React, y `off-grid` porque la vista de cierre coincide con la columna k=6 y el
checker la compara además con el centro del viewport. No se editaron ni
desactivaron las reglas. Las justificaciones están en `.taste-skill/waivers.json`.

La inspección cubrió 1440×900, 768×1024, 390×844, anchos de 1280, 1152, 1024 y
896 px y desbordamiento a 320×640. No hubo errores del navegador. La ejecución
cruda final cuenta 5 FAIL (las dos reglas anteriores repetidas entre
resoluciones) y 14 WARN; tras consolidar y aplicar las dos excepciones, el gate
reporta 12 avisos no bloqueantes y ningún FAIL abierto. Las capturas y el JSON
están en `.taste-skill/shots/landing-final`.

`copy-lint.mjs` sobre `rendered.html`: 0 FAIL, 1 WARN de cadencia de frases
(21 frases; media 7,7 palabras). `npm.cmd --prefix frontend run build`,
`npm.cmd --prefix frontend test` (20 pruebas) y
`npm.cmd --prefix frontend run lint` pasaron.

La versión de la skill es Taste 2.5.1: sus comprobadores son
`copy-lint.mjs` y `consistency.mjs`; `lint.mjs` e `inspect.mjs` no están
disponibles en esta versión.

### Avisos conservados

Los 12 avisos del gate cubren: entrada de scroll y animación ligada al scroll
del título; nombres de encabezados y tarjetas no reconocidos por el léxico del
checker; etiqueta de CTA; confirmación de fotografía de biblioteca; etiqueta
de navegación; carga de fuentes (falso positivo: fuentes locales en la build);
`og:image` pendiente; CTA largo sin acción en móvil; repetición del CTA en la
primera pantalla; y ritmo de copy. Se conservan para revisión editorial y
decisiones de publicación, no se presentan como fallos corregidos.

El gate alcanzó el límite de tres rondas. No se harán más cambios visuales en
esta revisión; cualquier iteración adicional requiere una nueva solicitud.

La inspección es evidencia local de presentación, no aprobación del SRS ni
autorización para procesar CV reales o publicar la aplicación. La revisión
manual de teclado/diálogo de impresión, lector de pantalla y PDF A4 sigue
pendiente.

## Registro anterior — no corresponde a la landing nueva

La copia independiente se conserva en `DESIGN_REVIEW_ANTERIOR.md`.

Resultado de la revisión anterior: GATE: OPEN 5 (rounds used up).

Revisión del 11 de noviembre de 2026, sobre la aplicación compilada.

## Resultado implementado

Taste 2.5.1 instalada y aplicada al proyecto existente. Página de software con
hero centrado, paleta blue-black-cornflower y tipografías Mona Sans / Geist Mono.
El CV Editorial usa Libre Baskerville; Esencial usa sans serif y Técnico usa
encabezados monoespaciados. El momento letters-assemble presenta Contenido.
Los ocho archivos de Taste incorporados coinciden con sus originales por hash.

Voz: español directo, acciones concretas y datos profesionales del fixture.
No se inventaron precios, contactos, testimonios, estadísticas ni marcas. CV IA
es el nombre existente del proyecto. No hay fotografías ni materiales de cliente
pendientes de reemplazar. Dominio canónico e imagen social pendientes de publicar.

## Evidencia funcional

- 17 pruebas backend aprobadas; Ruff y pip check correctos.
- 8 pruebas frontend aprobadas; typecheck y compilación correctos.
- Las tres plantillas conservan experiencia y habilidades del fixture existente.
- Una prueba comprueba que el HTML hostil se muestra como texto.
- Se comprueba el caso de un perfil sin experiencia sin inventar un cargo.
- Vite y `/health` responden HTTP 200 / `ok` en los puertos locales 5173 / 8000.
- Las fuentes previstas siguen visibles si la API está desconectada; su estado
  permanece `planned`, sin habilitar carga de archivos.

Estas pruebas son de renderizado y contratos; no son una prueba E2E de selección
de controles o del diálogo de impresión. La impresión interactiva y la revisión
del PDF resultante quedan para comprobación manual.

## Control visual de Taste

Se ejecutaron tres rondas del gate, capturas de escritorio y móvil, y el checker
de layout en 1440×900, 1024×768, 820×1180, 768×1024 y 390×844. Las capturas finales
están en `.taste-skill/shots/layout`; el informe de layout está en
`.local/taste-layout-report.txt`. El checker de layout devuelve código 1:
no se declara conformidad completa con la guía.

El checker de layout no encontró hallazgos en 1440, 1024, 820 y 768 px. En
390 px señaló la altura de tres pantallas del estudio de plantillas.

Se inspeccionaron las capturas de portada de escritorio y tableta, además de las
capturas iniciales de móvil y del documento. La revisión rápida de consistencia
incluye recorrido a 320 px. No sustituye la revisión manual de todas las
interacciones, accesibilidad con lector de pantalla ni la impresión del PDF.

### Cinco observaciones abiertas del gate

| Regla | Observación |
|---|---|
| card-layout | El catálogo usa cuatro tarjetas con la misma composición; Taste solicita más variedad visual. |
| copy-headings | El analizador no reconoce como nombres de sección dos encabezados en español, incluido «El contenido de tu CV». Requiere revisión editorial manual. |
| split-pair | Los controles tienen ancho máximo menor que la columna de la rejilla; Taste pide que lleguen al borde de la columna. |
| button-styles | Taste clasifica el espécimen tipográfico «Aa» como un tercer estilo de botón. Es parte de una etiqueta radio, no un botón adicional. |
| screen-height | El estudio ocupa tres pantallas en móvil para mostrar controles, hoja y notas; Taste exige una o dos. |

El resultado no es `GATE: PASS`. Se conservan los hallazgos en lugar de ocultar
elementos o modificar los comprobadores para obtener un aprobado.

### Excepciones registradas

- `container-edges`, `div#root`: el contenedor requerido por React no añade una
  sección visual; cabecera, contenido y pie usan los mismos márgenes.
- `no-visual`, Fuentes: se usan iconos reales de los formatos previstos. Una
  pantalla de importación ficticia podría hacer creer que la carga ya funciona.
- Dos propuestas de excepción no se aplicaron porque el gate final ya no
  encontró ese hallazgo: el blanco de la hoja A4 (`hole`) y los controles
  tipográficos (`card-visual`). No se contabilizan como aprobados por excepción.

### Avisos conservados

El gate informa 12 avisos adicionales:

- `assets`: la API rechaza el origen temporal del comprobador por CORS; los
  orígenes locales configurados sí están autorizados. No se amplió CORS para QA.
- `copy-buttons`: el léxico de verbos del comprobador no reconoce «Ver».
- `text-contrast` y `fade-cut`: parte del fragmento de CV de la portada entra en
  el fundido inferior; revisar su contraste y el punto donde termina el fragmento.
- `section-gaps`: diferencia entre los espacios antes y después de la portada.
- `copy-length`: más de 90 palabras en el catálogo de fuentes.
- `nav-current`: la navegación aún no marca la sección activa durante el scroll.
- `empty-area`: el pie conserva espacio vacío superior al objetivo de Taste.
- `share-meta`: aún no hay imagen social `og:image`.
- `action-repeat`: «Ver plantillas» aparece en navegación y portada.
- `row-lines`: ancho de la fila de texto del momento de Contenido.
- `copy-rhythm`: cadencia de frases similar según el analizador.

El estado OPEN se conserva conforme al límite de tres rondas de la skill.
Los resultados son evidencia local de esta revisión, no una aprobación funcional
del SRS ni una autorización de publicación.

## Rendimiento

El informe del script `perf.mjs` se guarda en `.local/taste-perf.json`. Sus
medidas de Chrome sobre CPU son una prueba local; no representan latencias de
usuarios reales ni garantizan rendimiento en producción.

Resultado: aproximadamente 278 KiB transferidos, sin contextos WebGL y con
desplazamiento de layout medido de 0.008 en escritorio y 0.000 en móvil. La CPU del equipo estaba ocupada
(alrededor del 50%), por lo que no se adoptan los tiempos como referencia.
El script devuelve código 1: señala cuatro iconos bajo el primer pliegue sin
carga diferida y dos consultas API bloqueadas por el origen temporal de QA.
También avisa del uso de tres familias tipográficas, necesarias para comparar
las variantes de CV. No se declara `perf: PASS`.
