# Landing de CV IA — inventario y dirección

Tipo: software. Cliente confirmado por la usuaria: CV IA.

## Inventario

| Campo | Dato disponible |
|---|---|
| Nombre | CV IA: currículums con inteligencia artificial, según el proyecto existente |
| Producto y público | Herramienta web de CV para personas que preparan su perfil profesional |
| Ubicación | Aplicación web local; sin dirección física ni dominio de producción aportados |
| Acción | Probar plantillas → `/studio` |
| Hechos | Tres plantillas, formato A4, tres colores y dos densidades |
| Restricción | Importación, persistencia de perfiles y adaptación con IA todavía pendientes |
| Contenido | Vista del CV ficticio, selección de diseños, personalización e impresión |
| Fotografías propias | Ninguna aportada |
| Marca | Identidad CV IA; se conserva el nombre y se usa la paleta asignada por Taste |
| Stack | React 19 + TypeScript + Vite en `frontend`; FastAPI en `backend` |
| Precios y testimonios | No aportados: se omiten |

## Tres direcciones asignadas

Los comandos de Taste asignaron estas composiciones de software, en este orden:

1. **Split:** explicación a la izquierda y documento a la derecha, alineados.
2. **Triptych:** titular, collage de resultados y acción en tres columnas.
3. **Collage:** ventana de producto recortada y una tarjeta de resultado.

Se eligió **Split**: permite mostrar el documento legible y completo en su
contenedor, con un acceso directo al estudio. Triptych añade complejidad de
movimiento para tres variantes; Collage volvería a introducir recortes que
ya dificultaban la lectura en la versión anterior.

Taste también asignó tres paletas: `white-link-blue`, `soot-pale-lime` y
`mint-pink-accounts`. Se usa la primera: blanco, gris y azul de tinta, vinculados
al papel y a los controles de una herramienta documental. Primera pareja
tipográfica asignada: Geist / Geist Mono.

**Idea:** comparar diseños de CV sin cambiar los hechos profesionales.

Voz: español directo, nombres de documentos y acciones concretas. Sin cifras de
contratación, historias profesionales, clientes o capacidades inventadas.

## Página implementada

- Portada split con vista HTML del CV y acción Probar plantillas.
- Tres tarjetas con muestras tipográficas reales; cada una abre su variante.
- Sección Contenido y diseño: hechos conservados, límites e impresión.
- Momento asignado `word-highlight`, con alternativa estática y movimiento reducido.
- Pie con acción principal y créditos.
- Estudio independiente en `/studio`, conservando personalización e impresión.

## Fotografía y licencia

Foto `d183` asignada por `photos.mjs`: cuaderno abierto y lápiz sobre una mesa.
Autor: Jan Kahánek. Licencia: CC0. Fuente:
https://commons.wikimedia.org/wiki/File:Tabel_day_1_(Unsplash).jpg

Archivos: `frontend/public/images/photo-d183*.webp`; procedencia y licencia en
`frontend/public/images/credits.json`. Se utiliza como detalle editorial de
biblioteca, no como fotografía de una oficina propia ni como prueba de clientes.
No se representa como fotografía del producto. No se aportaron fotografías
propias para reemplazarla.

## Estado de ejecución

Implementación y compilación realizadas. La inspección visual inicial quedó
incompleta al solicitar guardar el avance en GitHub. Leer `CONTINUAR.md` para
reanudar y `docs/DESIGN_REVIEW.md` para distinguir esta revisión de la anterior.
