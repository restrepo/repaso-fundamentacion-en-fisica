# Programa de repaso de Fundamentación en Física

Repositorio independiente del curso original. Estado: experimental, v0.1.

## Contenido

- `docs/`: sitio público de estudio y seguimiento.
- `programa.json`: registro maestro inicial; al cambiarlo actualizar también `docs/programa.json`.
- `fuentes/progreso/`: fuente LaTeX, contenido editable e inventario del documento de progreso creado con leccion-to-doc.
- `docs/apuntes/capitulo-4.html`: apuntes interactivos de ancho completo, con atribución original.
- `.github/workflows/pages.yml`: despliegue automático desde main con GitHub Actions.

## Publicación

Crear el repositorio nuevo, subir estos archivos a main, y elegir **Settings → Pages → Source → GitHub Actions**. El workflow se ejecutará tras cada push a main o manualmente. No es necesario modificar el repositorio original.

## Estado de validación

`python3 scripts/check_site.py` verifica la estructura. Las pruebas completas de navegador, aula y revisión por pares siguen pendientes. No distribuir evaluaciones reservadas ni datos personales; confirmar derechos de terceros antes de una liberación estable.
