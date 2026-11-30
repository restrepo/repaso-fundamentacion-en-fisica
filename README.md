# Programa de repaso de Fundamentación en Física

Repositorio independiente del curso original. Estado: experimental, v0.1.

## Contenido

- `docs/`: sitio público de estudio y seguimiento.
- `programa.json`: registro maestro inicial; al cambiarlo actualizar también `docs/programa.json`.
- `fuentes/progreso/`: fuente LaTeX, contenido editable e inventario del documento de progreso creado con leccion-to-doc.
- `docs/apuntes/capitulo-4.html`: apuntes interactivos de ancho completo, con atribución original.
- `.github/workflows/pages.yml`: despliegue automático desde main con GitHub Actions.

## Programa PER (ocho semanas)

- [Cronograma y seguimiento interactivo](https://restrepo.github.io/repaso-fundamentacion-en-fisica/programa/per.html): 8 semanas, aproximadamente 3 horas por semana.
- [Documento de lectura vertical](https://restrepo.github.io/repaso-fundamentacion-en-fisica/programa/per-documento.html): generado desde el mismo registro con leccion-to-doc. Regenerar con `python scripts/build_per_doc.py --skill /ruta/leccion-to-doc`.
- Fuente canónica: [fuentes/per/cronograma.json](fuentes/per/cronograma.json). Los estados y las evidencias se actualizan allí; no se confunden los materiales de apoyo con intervenciones realizadas.
- Regenerar: `python scripts/build_per.py --skill /ruta/leccion-a-deck`, empleando la versión suministrada de la skill (HTML autónomo). El script sincroniza también `docs/programa/per-cronograma.json`.
- Sin fecha de inicio acordada. Todas las semanas quedan pendientes de ejecución documentada.

## Publicación

Crear el repositorio nuevo, subir estos archivos a main, y elegir **Settings → Pages → Source → GitHub Actions**. El workflow se ejecutará tras cada push a main o manualmente. No es necesario modificar el repositorio original.

## Estado de validación

`python3 scripts/check_site.py` verifica la estructura. Las pruebas completas de navegador, aula y revisión por pares siguen pendientes. No distribuir evaluaciones reservadas ni datos personales; confirmar derechos de terceros antes de una liberación estable.
