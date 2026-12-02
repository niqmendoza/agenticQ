# PappU · Documentación funcional desde el segundo cerebro anterior

Borrador para revisión de Producto. Los criterios se derivan del corpus PappU publicado para la revisión Git `d6e4b02ee823`. El corpus conserva referencias a otros documentos y código de esa revisión. Los criterios indican su grado de respaldo documental.

## Guardar y reabrir una presentación

Como propietaria de una presentación, quiero guardar un cambio y volver a abrirla para continuar desde la última versión guardada.

| Criterio | Condición, acción y resultado esperado | Estado de la evidencia |
| --- | --- | --- |
| G-01 | Dada una presentación propia, cuando edito un texto, guardo el cambio y vuelvo a abrir la presentación, veo el texto editado. | El concepto describe recuperar cambios y habilita el recorrido con un proyecto de prueba. La acción para confirmar el guardado y el momento de persistencia requieren confirmación. |
| G-02 | Si se modificó la presentación desde otra sesión, definir cómo informa PappU el conflicto y qué versión muestra al reabrir. | Pregunta abierta. El corpus menciona recuperación de conflictos y versiones, sin detallar la resolución observable. |

La recuperación se refiere al documento de un proyecto propio. El corpus solo describe metadatos paginados en el listado y restringe la apertura del documento completo al propietario.

Fuentes del corpus `modulos/web/concepto-ui-editor.md` L3 y L12, `modulos/docs/concepto-api-projects-flujo.md` L11 y `modulos/docs/concepto-api-revisions-flujo.md` L11.

## Exportar una presentación

Como autora, quiero descargar una copia de una presentación para compartirla y poder mostrarla aunque no haya conexión.

| Criterio | Condición, acción y resultado esperado | Estado de la evidencia |
| --- | --- | --- |
| E-01 | Dada una presentación abierta, cuando elijo la exportación HTML, se inicia la descarga. Al abrir el archivo sin conexión, puedo leer el contenido y navegar entre las diapositivas. | Respaldado por la ficha de exportación HTML. El corpus no define el nombre del archivo. |
| E-02 | Si el entorno habilita PDF, la exportación toma un snapshot autorizado y ofrece su descarga privada al finalizar. | Condicional. La ficha describe la capacidad y el procesamiento. Queda pendiente confirmar el punto de entrada de usuario y sus estados visibles. |
| E-03 | Para un entorno con PDF deshabilitado, definir qué ve la autora al buscar la opción. | Pregunta abierta. El corpus permite determinar el estado configurado, pero no especifica si la opción se oculta o se deshabilita. |

Fuentes del corpus `modulos/web/concepto-ui-export.md` L3 y L12, `modulos/docs/concepto-api-pdf.md` L11 y `modulos/docs/concepto-api-pdf-flujo.md` L11.

## Consultar la biblioteca de fuentes

Como persona autorizada que edita un proyecto, quiero abrir su biblioteca y ver las fuentes disponibles para decidir si aportan evidencia a la presentación.

| Criterio | Condición, acción y resultado esperado | Estado de la evidencia |
| --- | --- | --- |
| F-01 | Dado un proyecto autorizado con la capacidad habilitada, cuando abro la biblioteca, veo las fuentes elegibles de su catálogo. | La ficha de UI respalda el acceso a la biblioteca. La ficha de catálogo respalda la elegibilidad y la paginación. |
| F-02 | Dada una fuente disponible en la biblioteca, cuando la abro, se muestra la previsualización de esa fuente. | Respaldado por la ficha del recorrido de biblioteca, bajo la capacidad y el fixture habilitados. Queda fuera de este criterio guardar una selección. |
| F-03 | Para una biblioteca sin contenido o un entorno con la capacidad deshabilitada, definir qué estado y acción se muestran. | Pregunta abierta. El corpus menciona un estado de capacidad, pero no especifica texto ni comportamiento para cada situación. |

Fuentes del corpus `modulos/web/concepto-ui-sources.md` L12, `modulos/web/concepto-ui-sources-flujo.md` L11, `modulos/docs/concepto-api-sources-flujo.md` L11 y `modulos/docs/concepto-api-sources.md` L11.
