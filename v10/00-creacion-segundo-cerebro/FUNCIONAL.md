# Historias funcionales en el segundo cerebro

La entrada funcional del corpus presenta cada recorrido con su actor, objetivo, criterios, preguntas abiertas y observaciones de versiones concretas. La ficha QC enlazada aporta escenarios y evidencia técnica cuando comparte el ID del recorrido.

| Salida | Contenido |
| --- | --- |
| `corpus/funcional/index.md` | Recorridos ordenados por actor, con enlaces desde la portada y el índice OKF. |
| `corpus/funcional/<historia>.md` | Historia y criterios Dado, Cuando y Entonces, con su estado, respaldo y discrepancias. |
| `historias-funcionales.json` | IDs, títulos, alias, huellas y rangos exactos por criterio. |
| `fuentes-funcionales.json` | Inventario versionado y fragmentos citados, una vez por rango. |
| `cambios-funcionales.json` | Altas, cambios, bajas y casos previos que requieren revisión. |
| `vinculos-ejecucion.json` | Definiciones Playwright para criterios aprobados, con controles, fixture y citas al commit. |

## De fuentes a historias

1. Armá el manifiesto a partir de [las fuentes de ejemplo](ejemplos/fuentes-funcionales.demo.json). Para cada fuente, declará tipo, versión y estado. Indicá a la persona responsable de toda fuente aprobada. Usá Markdown o TXT. Si la fuente original tiene otro formato, usá una transcripción autorizada y conservá la referencia a su versión. Guardá los archivos junto al manifiesto o debajo de esa carpeta e incluí material autorizado para publicar.
2. Usá [la historia de ejemplo](ejemplos/historias.demo.json). Redactá el objetivo en términos del actor y elegí alias del vocabulario del producto. Usá IDs estables en minúsculas. Escribí cada criterio como condición inicial, acción y resultado observable.
3. Si el analista confirmó un criterio, declaralo aprobado, identificá a quien lo revisó y citá el rango de la historia, manual o decisión aprobada que lo sustenta. La herramienta verifica el rango y la atribución. El analista verifica que el texto respalde el esperado. Con código, una demo o información incompleta, redactá el criterio como propuesto o pendiente y anotá la pregunta que permitiría confirmarlo.
4. Registrá el comportamiento observado con una fuente de tipo `observacion` que identifique la versión. Si difiere del criterio, describí la diferencia. Un criterio aprobado conserva su esperado y permite comprobar la desviación en QA.

Usá un solo inventario por aplicación y adjuntá únicamente los rangos pertinentes. El comando resume el inventario o recupera un rango específico.

~~~sh
python v10/00-creacion-segundo-cerebro/scripts/recuperar_funcional.py procesar --id DEMO-fuente --fuentes "FUENTES.json" --rango historia-demo 3 3
python v10/00-creacion-segundo-cerebro/scripts/publicar.py procesar --id DEMO-cerebro --mapa "MAPA" --taxonomia "TAXONOMIA.json" --revision "FICHA.json" --historias "HISTORIAS.json" --fuentes-funcionales "FUENTES.json"
~~~

Repetí `--rango FUENTE DESDE HASTA` para reunir fragmentos de varias fuentes en una llamada. El JSON del lote conserva una sola entrada por rango idéntico, incluye los documentos consultados y respeta `--max-chars`.

Repetí `--historias` para publicar varios archivos. También podés publicar propuestas con `--historias` cuando todavía faltan fuentes funcionales. El código 3 conserva la publicación con pendientes. Para una actualización, pasá `--anterior` con el bundle anterior y suministrá las historias vigentes y sus fuentes. Pasá `--casos-previos` con una entrega 02 para localizar automáticamente casos afectados. Se detectan cambios del criterio, su alcance de actor y objetivo, o sus referencias funcionales. Una actualización de la observación por sí sola conserva la huella del esperado.

## Usar la historia en documentación y QA

Para redactar documentación funcional, abrí la nota del recorrido desde la portada. Para recuperar la estructura y el respaldo original de un criterio, usá el ID, el título o un alias de la historia.

~~~sh
python v10/00-creacion-segundo-cerebro/scripts/recuperar_funcional.py procesar --id DEMO-criterio --cerebro "ENTREGA_00" --historia "Seguimiento de trámite" --criterio mostrar-estado-y-referencia --con-fuentes
~~~

En el encargo 01, agregá `"historia_funcional": "consulta-tramite"` al recorrido. Agregá `"criterios_funcionales": ["mostrar-estado-y-referencia"]` para acotar el alcance. Sin selección explícita se solicitan todos los criterios de la historia. Usá `--cerrar-funcional` si todo el encargo está vinculado a historias. Para un encargo mixto, pasá una `--revision` con los recorridos sin historia. El análisis prioriza los recorridos del encargo, recupera criterios completos, comparte el mismo extracto entre recorridos y registra los criterios que quedaron fuera del presupuesto.

En 02 declará `"criterios_funcionales": ["mostrar-estado-y-referencia"]` en el caso del recorrido. El publicador agrega el extracto citable del criterio y genera `trazabilidad-funcional.json` con los casos, sus títulos en el CSV y la cobertura por criterio. Los criterios propuestos, pendientes o recortados quedan como brechas. Para continuar, confirmá el criterio en la historia o recuperá el contexto faltante. En 03 el dictamen muestra los resultados de los casos y la cobertura por criterio funcional.

## Reutilizar controles y datos de ejecución

`publicar.py --vinculos ARCHIVO.json` recibe una lista de objetos. Cada objeto declara `id`, `historia`, `criterio`, `controles` como mapa de alias a selectores, `fixture` con `id` y `precondiciones`, `ejecucion` con `browser_path`, `browser_steps` y `criteria`, y `evidencia` con las rutas, líneas y localizadores del commit. La huella vincula esa definición técnica al commit y al criterio aprobado. La evidencia respalda la definición y la ejecución observa si los controles funcionan en el entorno.

En 01, los vínculos de criterios frontend recuperados van en un JSON aparte. El analista puede redactar historias usando el contexto funcional. En el diseño 02, agregá `vinculo_funcional` con el ID que quieras usar. El publicador incorpora sus controles, la precondición de la fixture y los pasos. Completá el perfil del entorno con URL, rutas habilitadas, sesión y alias de variables. La fixture especifica qué datos hay que preparar. Si coincide el nombre de un selector con otro valor, o cambia el criterio respaldado, el publicador pide resolver la discrepancia.

Para una actualización, suministrá los vínculos vigentes y la entrega 02 anterior. El informe identifica los casos cuyo vínculo cambió o se retiró. Para retirar todos los vínculos, suministrá un archivo con una lista vacía.

El análisis guarda una sola ficha estructurada y un solo extracto por criterio compartido. La sección `funcional` de `analisis.json` declara la versión 2 y un mapa por historia y criterio. Cada recorrido indica con `true` que el criterio se recuperó y con `null` que quedó fuera del presupuesto. El contrato que consumen los casos en `reglas.json` conserva los criterios por recorrido.

## Piloto de PappU

Probar tres recorridos con el mismo commit, modelo, presupuesto y encargo en V3 y con historias funcionales. El alcance inicial propuesto incluye guardar y volver a abrir una presentación, exportar una presentación y consultar la biblioteca de fuentes de un proyecto. Confirmar con un analista los criterios y las variantes aplicables antes de calificar la cobertura.

| Control | Qué registrar |
| --- | --- |
| Utilidad funcional | Criterios respaldados, preguntas que el analista resolvió y coherencia entre la historia publicada y la documentación. |
| Utilidad para QA | Casos que QA pudo diseñar sin agregar supuestos sobre los esperados. Criterios aprobados con caso y motivos de los pendientes. |
| Recuperación | Criterios completos desde el primer contexto, omitidos, ampliaciones manuales y caracteres por paquete. |
| Consumo | Tokens nativos de entrada, salida y caché por etapa. Registrar los faltantes de telemetría por separado del tamaño del contexto. |
| Mantenimiento | Cambiar un criterio de la muestra, republicar y confirmar qué casos marca el informe de impacto. |

El caso aprobado y el candidato del ejemplo verifican el circuito con archivos sintéticos. El piloto de producto se hace con fuentes y decisiones de PappU.
