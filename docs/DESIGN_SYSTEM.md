# Diseño de la página y los currículums

Tipo: software. Diseño local del proyecto CV IA.

Referencia solicitada: [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill),
versión instalada 2.5.1. Instalación global en
`C:/Users/momoy/.codex/skills/taste-skill`; disponible para siguientes turnos.

## Dirección visual

Composición `centred`, paleta `blue-black-cornflower`, familia Mona Sans y
Geist Mono, radios `soft`. La paleta separa la interfaz oscura del papel blanco
del currículum. El estado del reparto se conserva en `.taste-skill`.

Voz: frases directas en español, centradas en plantilla, contenido e impresión;
sin testimonios, métricas de contratación ni capacidades inventadas.

- Márgenes simétricos y jerarquía tipográfica; controles con estados de selección.
- Tres variantes del mismo documento: Esencial, Editorial y Técnico.
- Colores de CV: grafito, bosque y azul; espaciado amplio o compacto.
- Movimiento de entrada del hero y momento `letters-assemble` en Contenido.
  Los módulos originales de Taste se conservan sin modificar en `public/taste`.
  No se añaden animaciones a los documentos impresos.
- Foco visible, controles radio nativos con etiquetas y menú móvil con Escape.
- Las preferencias de movimiento reducido desactivan las transiciones.
- Se mantienen los contratos de `/health` y el catálogo de fuentes.

La regla de Taste que evita notas de ejemplo en páginas comerciales se adapta
al requisito del proyecto de identificar datos sintéticos: el CV de demostración
mantiene su aviso de datos ficticios, también al imprimir. La aplicación sigue
informando que la carga, el guardado de perfiles y la IA están pendientes.

## Datos y componentes

`frontend/src/data/demoResume.ts` usa directamente
`docs/fixtures/sample-cv-synthetic.json`. Las plantillas no crean formación,
certificaciones, métricas ni experiencias que no estén en ese archivo.

`ResumeDocument.tsx` presenta los hechos; `ResumeStudio.tsx` controla el aspecto.
React escapa el texto; no se usa HTML arbitrario. Los hechos se conservan al
cambiar plantilla. Las preferencias de diseño viven en memoria y se reinician
al recargar; no existe persistencia del perfil.

## Impresión

El botón Imprimir CV abre el diálogo nativo del navegador. Se puede elegir
Guardar como PDF allí; es una impresión del perfil sintético, no el servicio
de exportación ni el MVP documental del Sprint 3.

El CSS `@media print` excluye navegación, controles, otras secciones y pie de
página. `@page` define A4 y márgenes de 18 mm; el documento conserva texto HTML
seleccionable. El usuario debe desactivar encabezados y pies del navegador.
La impresión interactiva y la reextracción del PDF requieren revisión manual;
no se consideran verificadas por una compilación correcta.

## Recursos y licencias

- Taste: MIT, aviso en `frontend/public/taste/LICENSE`.
- Iconos PDF/DOCX: vscode-icons, MIT, aviso en `public/icons/LICENSE-vscode-icons`.
- LinkedIn: gilbarbara/logos, CC0; marca de su titular. Se presenta como fuente
  prevista, sin implicar afiliación ni integración operativa.
- Procedencia detallada en `public/icons/icons-credits.json`.
- Mona Sans, Geist Mono y Libre Baskerville se solicitan a Google Fonts.
  Se conservan alternativas locales si la conexión no permite cargarlas.
- No se usan fotografías ni datos de personas reales. La identidad CV IA
  proviene del proyecto; no se acuñó un nombre comercial nuevo.
- El dominio canónico y la imagen social quedan pendientes de publicación.

## Validación

El comando `scripts/check-windows.ps1` verifica las pruebas, Ruff, tipos y build.
Los tests de `ResumeDocument.test.tsx` comprueban la conservación de hechos en
las tres plantillas, escape de contenido hostil y un perfil sin experiencia.

Las capturas y la revisión de Taste se generan en `.taste-skill`, usando Chrome
sin ventana. El resultado final y sus límites se registran en
`docs/DESIGN_REVIEW.md`.
