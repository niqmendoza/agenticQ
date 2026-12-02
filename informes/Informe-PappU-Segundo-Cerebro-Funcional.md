# Piloto de PappU · Segundo cerebro funcional de V10

**2 de diciembre de 2026 · PappU `d6e4b02ee8235702a91c7a6ce17a5324719eb01d`**

El segundo cerebro nuevo permitió que un agente aislado elaborara documentación funcional de tres recorridos y usara ese documento como base para ocho casos manuales. Un caso de exportación HTML quedó respaldado por una decisión histórica de producto, seis quedaron como candidatos y PDF quedó bloqueado hasta confirmar el canal y su disponibilidad. La publicación automatizable del caso HTML se logró agregando selectores verificados y un perfil de ejecución. El preflight terminó con cero intentos.

[Entrada del segundo cerebro](piloto-pappu-funcional/ahora/cerebro/corpus/funcional/index.md) · [Documentación funcional generada](piloto-pappu-funcional/ahora/consumo/documentacion-funcional.md) · [Casos derivados](piloto-pappu-funcional/ahora/consumo/casos.md)

## Método

El brazo anterior se ejecutó en una copia de V10 fijada en `b1fc51c` y leyó solo el bundle histórico de PappU. Otro agente publicó la capa funcional con fuentes versionadas de la aplicación. Un tercer agente leyó exclusivamente ese bundle nuevo, redactó la documentación y luego usó su propio documento para definir los esperados de QA. La rúbrica se preparó por separado a partir de Git. A los dos brazos se les dieron los mismos tres recorridos y un presupuesto inicial de 16.000 caracteres en 01.

Se hicieron dos comparaciones. La primera usa el segundo cerebro histórico de PappU, por módulos, con sus 78 conceptos. La segunda recompone un control pequeño de V3, con idénticos conceptos, taxonomía y tres fichas QC en ambos lados. Solo al segundo lado del control se le agregan las historias y la recuperación directa. El control compara el contexto publicado por los scripts.

[Referencia histórica y comandos](piloto-pappu-funcional/antes/resumen.json) · [Método y resultados del bundle nuevo](piloto-pappu-funcional/ahora/resumen.json) · [Rúbrica independiente](piloto-pappu-funcional/rubrica-independiente.md) · [Mediciones del control V3](piloto-pappu-funcional/control-v3/metricas.json)

## Qué cambió entre las dos corridas

| Control | Bundle histórico | Bundle con historias |
| --- | --- | --- |
| Primer contexto de 01 | 3 conceptos principales en 9 extractos | 8 criterios completos en 8 extractos, incluido el estado de revisión |
| Ampliación | 7 rangos agregados en una consulta adicional | 0 para cerrar el análisis de los 3 recorridos |
| Texto extraído | 10.380 caracteres iniciales y 14.919 acumulados | 5.295 caracteres de texto en el primer contexto |
| Documentación | 3 historias y 8 criterios en borrador, con dudas y respaldo registrados por el redactor | 3 historias y 8 criterios trazados al corpus, incluidas referencias a contratos y observaciones históricas |
| Diseño | 3 casos diseñados, 1 condicional, 1 candidato y 3 pendientes, según los estados del brazo histórico | 1 caso respaldado, 6 candidatos y 1 bloqueado, según los estados funcionales publicados |

El corpus nuevo conserva 94 de los 95 Markdown históricos byte a byte. Modifica el índice para enlazar cuatro archivos funcionales y conserva los 78 conceptos. Una republicación reprodujo los 104 archivos inventariados en el recibo. El diagnóstico registró 229 enlaces resueltos y cero enlaces rotos. La recuperación puntual de exportación con todas sus fuentes excedió 8.000 caracteres y funcionó al pedir solo el criterio de HTML aprobado. [Integridad y recuperación](piloto-pappu-funcional/ahora/resumen.json)

La corrida histórica requirió más lectura acumulada. En el **control V3 de tres escenarios comparables**, la recuperación directa entregó tres extractos en vez de seis y prácticamente el mismo texto, **2.534 frente a 2.521 caracteres**. Solicitar los ocho criterios elevó el texto publicado a 5.295 caracteres. El beneficio comprobado es acceso directo, trazabilidad y menor necesidad de ampliar en el caso histórico. El ahorro de tokens nativos sigue por medir. [Control V3](piloto-pappu-funcional/control-v3/metricas.json)

## Evaluación de la documentación y las pruebas

| Recorrido | Qué mejoró | Brecha observada |
| --- | --- | --- |
| Guardar y reabrir | El documento nuevo explicita persistencia activa, confirmación de guardado y una segunda sesión de la misma cuenta. Generó además una variante por interrupción que conserva el cambio. | Falta el caso de conflicto entre dos ediciones desde la misma revisión y cotejar el estado visible antes de recibir el guardado. |
| Exportar | Separó la acción explícita y el contenido del HTML, la apertura offline y la disponibilidad de PDF. El caso HTML declara un marcador sintético observable. | Quedan por definir los criterios de fidelidad visual y cubrir la advertencia por recursos remotos sin bytes. PDF requiere confirmar un canal y su configuración. |
| Biblioteca de fuentes | Los casos distinguen habilitación, elegibilidad del catálogo y lectura de una vista previa concreta. La paginación se formuló como caso candidato. | Hay que separar la continuación de API de lo que efectivamente muestra la UI y documentar la variante con la capacidad apagada. Guardar una selección queda fuera del alcance de consulta inicial. |

La evidencia de aprobación de HTML proviene de las decisiones registradas en Q-022 y Q-027. Se aplicó al criterio de descarga explícita del HTML de la presentación, con atribución histórica. Los demás esperados conservan su estado pendiente de confirmación. Este piloto evaluó la calidad del material y la trazabilidad de diseño, sin una sesión nueva de aprobación con Producto. [Documentación generada](piloto-pappu-funcional/ahora/consumo/documentacion-funcional.md) · [Matriz de referencia](piloto-pappu-funcional/rubrica-independiente.md)

### Qué llegó al CSV y a ejecución

1. **Desde el segundo cerebro solamente.** La etapa 02 recuperó dos extractos del documento generado. El agente produjo un CSV manual de 12 columnas con `Pending Revision` para el caso HTML. El intento de publicación automatizada se frenó al faltar un control Playwright declarado. Un segundo pase registró los ocho criterios como trazabilidad de diseño, sin casos ejecutables. [CSV manual](piloto-pappu-funcional/ahora/consumo/casos-manuales-borrador.csv) · [Informe de consumo](piloto-pappu-funcional/ahora/consumo/resumen.json)
2. **Con datos técnicos complementarios.** Verifiqué en el commit los controles del listado de proyectos y el botón de exportación, y reusé el perfil histórico de sesión sin credenciales. La etapa 02 publicó una suite Playwright y un CSV con un caso vinculado al criterio aprobado. Su verificación busca dos marcadores sintéticos en la descarga. El entorno sigue requiriendo la presentación descartable y una cuenta de QA. [Diseño asistido](piloto-pappu-funcional/ahora/prueba-asistida/diseno.json) · [CSV oficial](piloto-pappu-funcional/ahora/prueba-asistida/entrega-02/casos-qa.csv) · [Trazabilidad](piloto-pappu-funcional/ahora/prueba-asistida/entrega-02/trazabilidad-funcional.json)
3. **Preflight.** La URL local del perfil estaba inaccesible y las credenciales de la cuenta sintética estaban ausentes. El dictamen registra cero intentos. El piloto acredita diseño y publicación estática, con ejecución de producto pendiente. [Dictamen](piloto-pappu-funcional/ahora/prueba-asistida/preflight/dictamen.json)

## Cambios para la siguiente corrida

1. **Vincular criterios con insumos de ejecución.** Incorporar al segundo cerebro referencias opcionales a control UI, capacidad requerida, perfil de sesión y fixture reproducible. El caso HTML mostró exactamente qué necesita completar QA al pasar de historia a Playwright.
2. **Validar el alcance con Producto antes de publicar la suite.** Confirmar los esperados de guardado y fuentes. Acordar la señal visible de guardado, el tratamiento del conflicto y si paginación o PDF forman parte de esta corrida.
3. **Medir con una comparación por etapa.** Capturar tokens nativos de creación, lectura y diseño con los mismos recorridos y modelo. Registrar cuántos casos salen listos sin ampliaciones ni ajustes de selectores.

Durante el piloto se corrigió un error del harness que impedía recuperar historias cuando el encargo omitía la lista opcional de prioridades. El control V3 se repitió sin ese campo y el ZIP incorpora la corrección. [Regresión de recuperación funcional](../v10/00-creacion-segundo-cerebro/scripts/test_cerebro.py)
