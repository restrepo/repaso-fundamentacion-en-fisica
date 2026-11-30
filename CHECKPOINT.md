# CHECKPOINT — Repaso de Fundamentación en Física
**Fecha:** 29 de noviembre de 2026 (Colombia). Estado: publicación experimental, validación parcial.

## Publicación confirmada
- Repositorio independiente: https://github.com/restrepo/repaso-fundamentacion-en-fisica
- GitHub Pages: https://restrepo.github.io/repaso-fundamentacion-en-fisica/
- Fuente de despliegue: GitHub Actions, rama main; despliegue observado: [46327531235](https://github.com/restrepo/repaso-fundamentacion-en-fisica/actions/runs/46327531235).
- Portada, [capítulo 4](https://restrepo.github.io/repaso-fundamentacion-en-fisica/apuntes/capitulo-4.html) y [documento de progreso](https://restrepo.github.io/repaso-fundamentacion-en-fisica/programa/progreso.html) accesibles.
- Repositorio original no modificado durante esta recuperación.

## Evidencia de prueba en navegador (escritorio)
| Prueba | Resultado |
|---|---|
| Portada y enlaces a apuntes y progreso | Correcto |
| Carga de capítulo 4 | Correcto |
| Renderizado de fórmulas | Correcto en muestras observadas |
| Recursos integrados en DOM | 72 |
| Expandir todo | 178 elementos details abiertos (incluye elementos anidados) |
| Contraer todo | 0 elementos details abiertos |
| Abrir recurso de cargas en la vida cotidiana | iframe creado, imágenes y contenido visibles |
| Cerrar y liberar memoria | iframe retirado; los 72 contenedores permanecen |
| Ancho en escritorio (viewport 1363 px) | body 1348 px; ancho de desplazamiento 1348 px; sin desbordamiento horizontal observado |

## Pendiente
1. Prueba sistemática de los 72 recursos, incluidos controles y persistencia de estado; no enviar formularios externos durante pruebas.
2. Validar en anchos de celular y dispositivos reales; revisar accesibilidad con teclado.
3. Revisión científica de las explicaciones, imágenes, gráficos y actividades; prueba en aula.
4. Completar capítulos 0–3 a partir de sus fuentes canónicas, empezando por capítulo 1 (presentación ya regenerada).
5. Actualizar registro maestro, portada, fuente editorial y documento de progreso cuando exista nueva evidencia de contenido o validación completa.

No declarar el capítulo 4 ni el programa como estables todavía. Mantener las convenciones del curso, el ancho disponible y los elementos interactivos; excluir datos personales y evaluaciones reservadas.

## Recuperación del programa PER — 29 de noviembre de 2026
- Cronograma revisado de ocho semanas recuperado, con unidades primero; 3 h/semana.
- Fuente: `fuentes/per/cronograma.json`; seguimiento: `docs/programa/per.html`, generado con leccion-a-deck.
- Próximo paso: semana 1. No hay avances PER semanales confirmados ni fecha de inicio acordada.
- Verificación: estructura del sitio y presencia de 16 diapositivas y cromo comprobadas. Validación visual pendiente (Chromium no disponible en el entorno de construcción).

- Versión de lectura vertical PER: `docs/programa/per-documento.html`, generada con leccion-to-doc desde el registro maestro; índice, cronograma y 16 subsecciones colapsables.
