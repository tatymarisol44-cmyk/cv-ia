REVISIÓN EN CURSO — landing nueva, punto de trabajo para continuar.

## Estado actual — 11 de noviembre de 2026

La usuaria pidió guardar todo el proyecto en GitHub para continuar después.
La landing nueva usa split, blanco/azul y Geist; el estudio de CV se separó en
`/studio`. El inventario, las tres direcciones y la fotografía CC0 están en
`LANDING_BRIEF.md`. Los pasos de continuación están en `../CONTINUAR.md`.

Tipos, las 8 pruebas frontend y build pasaron durante la implementación.
La nueva inspección a 1440, 768 y 390 no tiene informe final: dejó capturas
parciales de escritorio y una advertencia por el uso de `../` en la ruta del
perfil de Chrome. No se declara `PASS`, ni se afirma que se revisaron los tres
tamaños. Reanudar con un perfil dentro del proyecto y revisar los resultados.

La versión instalada es Taste 2.5.1. Se verificó que el repositorio de la skill
expone `copy-lint.mjs` y `consistency.mjs`; los nombres `lint.mjs` e `inspect.mjs`
del ejemplo de solicitud no existen en esta versión.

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
