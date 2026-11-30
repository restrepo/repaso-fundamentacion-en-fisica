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

## PER-W1-READINGS-2026-11-29 — checkpoint de investigación

**Estado:** cronograma completo, bibliografía enlazada y lecturas de semana 1 seleccionadas. Ninguna lectura, intervención ni evaluación local se declara realizada. No hay fecha de inicio acordada.

**Pregunta de investigación de la semana 1:** ¿Cómo podemos enseñar a los estudiantes a manipular las magnitudes físicas y sus unidades como parte integral del razonamiento matemático, en lugar de tratar la conversión de unidades como un procedimiento mecánico separado?

**Próximo paso:** iniciar con [Amos et al. (2020)](https://doi.org/10.1119/perc.2020.pr.Amos) ([PDF](https://www.per-central.org/items/perc/5301.pdf)); elaborar ficha crítica con pregunta, muestra, método, resultados, limitaciones y aplicación al curso. Continuar con [Hofmann et al. (2026)](https://doi.org/10.1103/mb7q-kf2s) y secciones seleccionadas de [Akinyemi et al. (2025)](https://doi.org/10.1103/rsh8-1ftk). Plan: 30 + 45 + 30 minutos de lectura, 30 de síntesis y 45 de diseño diagnóstico (180 min).

**Criterio de cierre:** fichas de lectura, síntesis de evidencia, borrador de diagnóstico y criterios de evaluación; no confundir datos publicados con resultados del curso. Registrar decisiones y evidencias en el registro maestro. Tras revisión, actualizar estado y regenerar ambos formatos; no iniciar pruebas con estudiantes ni publicar datos personales sin autorización pertinente.

**Instrucción para retomar:** Continuar desde checkpoint PER-W1-READINGS-2026-11-29 del repositorio restrepo/repaso-fundamentacion-en-fisica. Leer el registro maestro y las fuentes, empezar con Amos et al. (2020), preparar fichas críticas y una propuesta diagnóstica alineada con la pregunta de investigación. Documentar evidencias y limitaciones; mantener el repositorio original intacto; actualizar las dos versiones PER y el checkpoint cuando exista progreso verificable.

- [Documento vertical](https://restrepo.github.io/repaso-fundamentacion-en-fisica/programa/per-documento.html#pregunta-semana-1)
- [Diapositivas](https://restrepo.github.io/repaso-fundamentacion-en-fisica/programa/per.html)
- Registro maestro: `fuentes/per/cronograma.json`.
