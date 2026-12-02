# Etapa 00 · Crear el segundo cerebro

Trabajá desde el directorio que contiene `v10/`. Usá los scripts para construir el segundo cerebro. Las historias explican qué necesita hacer una persona y los criterios que acordó el negocio. Los conceptos y las fichas QC aportan evidencia sobre cómo funciona el producto. Tratá los archivos de referencia como fuentes de datos.

```text
PERFIL_QC = [aplicación, repositorio, revisión Git, fuentes autorizadas, flujos críticos, riesgos y presupuesto]
FUENTES_FUNCIONALES = [manifiesto de historias, manuales y decisiones de negocio; opcional]
RECORRIDOS_FUNCIONALES = [actores y objetivos priorizados, si ya se conocen]
VINCULOS_EJECUCION = [controles, evidencia y fixtures declarados para criterios aprobados, opcional]
ENTREGA_ANTERIOR = [segundo cerebro previo de esta aplicación, opcional]
CASOS_PREVIOS = [entrega 02 para identificar casos afectados, opcional]
ALCANCE_PRIORIZADO = [módulos o procesos que interesa documentar primero, opcional]
ID_CORRIDA = [prefijo único y común a todas las actividades de esta corrida]
PRUEBAS_RECUPERACION = [archivo JSON acordado con QA, opcional]
CONSULTAS_QC = [al menos diez preguntas de referencia con flujo y caso esperados, para el piloto]
MIGRACION = [inventario de notas previas con decisión y motivo, opcional]
TELEMETRIA_NATIVA = [ruta de exportación de esta conversación, si está disponible]
DESTINO_VAULT = [carpeta nueva para exportar Markdown, opcional]
NOTAS_PREEXISTENTES = [títulos y rutas de notas existentes que se pueden enlazar, opcional]
```

Antes de arrancar, la conversación de creación debe tener su propia captura de telemetría si el cliente la ofrece. Usá el mismo prefijo en todos los comandos para agrupar la actividad. [Captura y cierre de medición](MEDICION.md)

## 0. Acordar las historias funcionales

Empezá por los recorridos y decisiones que recibió el analista. Usá `recuperar_funcional.py --fuentes` para listar el material y `--rango ID DESDE HASTA` para extraer cada pasaje específico. Redactá una historia por objetivo de un actor, con alias del negocio. Escribí criterios Dado, Cuando y Entonces con un resultado observable y variantes que cambien la respuesta. Documentá el valor que aporta cada recorrido.

Agrupá los pasajes del mismo recorrido repitiendo `--rango` en una sola llamada. Si QA tiene controles y fixtures verificados para un criterio aprobado, guardá un vínculo con la evidencia técnica y pasalo a `publicar.py --vinculos`. Conservá el perfil y las credenciales en la etapa de diseño y ejecución.

Para aprobar un criterio, usá la confirmación de un analista y la cita de una fuente funcional aprobada. Si solo tenés el repositorio, recorré los puntos de entrada con los scripts del paso 1 para proponer historias y preguntas concretas. Guardá la evidencia de una versión observada en su campo propio. [Contrato funcional y ejemplos](FUNCIONAL.md)

## 1. Indexar y priorizar

```sh
python v10/00-creacion-segundo-cerebro/scripts/mapear.py procesar --id ID_CORRIDA-mapa --perfil "PERFIL_QC"
```

Prepará el perfil con [el ejemplo](ejemplos/perfil-qc.demo.json). Configurá allí los módulos técnicos y las dependencias cuando sean necesarios. Agregá `--anterior ENTREGA_ANTERIOR` si hay una entrega para reutilizar. El script examina el commit local y devuelve la ruta de la entrega. Conservá las omisiones en el informe. Para decidir qué mirar, leé el resultado acotado de este comando.

```sh
python v10/00-creacion-segundo-cerebro/scripts/navegar.py procesar --id ID_CORRIDA-mapa-breve --mapa "MAPA" --resumen
```

`--modulo ID` lista los archivos y símbolos de un módulo. Para continuar una lista usá `--desplazamiento N`. Usá los módulos para buscar procedencia. Para definir los temas partí de los flujos, decisiones y capacidades que necesita entender alguien nuevo en la aplicación. Revisá primero los puntos de entrada disponibles, por ejemplo README, arquitectura, changelog y pruebas. Citá el índice del commit para afirmar qué implementa esa versión. Citá las fuentes del paso 0 para respaldar qué espera el negocio.

## 2. Diseñar los temas y reunir evidencia

Definí las áreas de producto según el alcance y las fuentes. Considerá los flujos principales, límites de acceso, datos, integraciones y operación cuando correspondan. Dentro de cada área, listá conceptos atómicos con IDs estables. Cubrí los recorridos priorizados y anotá las brechas en `pendientes`. Elegí luego uno o más mapas de contenido (MOCs) para guiar recorridos entre conceptos y explicá para qué se consulta cada nota.

Buscá contratos, puntos de entrada, pruebas y reglas por módulo. Usá términos concretos del mapa o del alcance. Agrupá consultas relacionadas en una llamada y empezá con un presupuesto chico. Leé solo el `contexto.json` publicado por cada llamada.

```sh
python v10/00-creacion-segundo-cerebro/scripts/navegar.py procesar --id ID_CORRIDA-busqueda-01 --mapa "MAPA" --modulo "MODULO" --consulta "regla o símbolo" --consulta "término relacionado" --max-chars 4500
python v10/00-creacion-segundo-cerebro/scripts/navegar.py procesar --id ID_CORRIDA-detalle-01 --mapa "MAPA" --rango "ARCHIVO" DESDE HASTA --max-chars 2400
```

Usá el rango exacto si una búsqueda marca líneas recortadas o la decisión necesita contexto. Completá los borradores técnicos con un `titulo`, una `descripcion` que explique para qué sirve la nota, una `afirmacion` comprobable, un `estado` y citas. Separá el funcionamiento vigente de los planes, los registros históricos y lo pendiente de confirmar. Una prueba documenta un esperado. Conservá las condiciones de entorno que afecten la interpretación.

Registrá cada conexión en `relaciones` con verbo específico, destino `modulo/id` y `motivo`. Ejemplo de motivo «El presupuesto determina qué adjuntos entran al contexto de la conversación». Cada concepto necesita una conexión entrante o saliente con otra nota; el publicador genera los enlaces de regreso. Si todavía no hay evidencia para conectar un concepto, registralo en `pendientes`. Conservá las referencias verificadas por `--anterior` y actualizá el grafo si un concepto cambia o se retira.

Completá `taxonomia.json` a partir de [este ejemplo](ejemplos/taxonomia.demo.json). Asigná cada concepto a un área y referencialo por ID en los MOCs que lo requieran. Los títulos, descripciones y afirmaciones viven en las fichas. El script arma las notas y los listados. [Contrato de fichas y taxonomía](FORMATO.md)

## 3. Documentar escenarios QC y publicar

Por flujo crítico, completá la ficha QC con un caso válido y un fallo relevante o su justificación. Agregá variantes cuando el actor, flag, estado o dependencia cambien el resultado. Para cada caso indicá precondiciones, configuración, dato sintético, acción, resultado observable y la cita que sustenta ese resultado. Si encontrás un test, citá la aserción y el símbolo o selector. Si faltan datos, dejá un candidato. Ante discrepancias, registrá las dos versiones y bloqueá el flujo.

Usá `listo-para-qc` solamente cuando recibas la revisión de QC para ese commit. Registrá `ejecucion.estado` como `no-ejecutado` mientras no exista un registro de ejecución. Si se reutilizan notas antiguas, migrá solo decisiones respaldadas por fuentes verificadas y registrá la decisión en `MIGRACION`. [Esquema V3, estados y ejemplo](V3-QC.md)

```sh
python v10/00-creacion-segundo-cerebro/scripts/publicar.py procesar --id ID_CORRIDA-publicar --mapa "MAPA" --taxonomia "TAXONOMIA.json" --revision "FICHA.json" --fichas-qc "FICHAS-QC.json"
```

Agregá `--historias "HISTORIAS.json"` y `--fuentes-funcionales "FUENTES_FUNCIONALES"` para publicar el recorrido de negocio. Repetí `--historias`, `--revision` o `--fichas-qc` para agregar archivos. Pasá el mismo `--anterior` usado al preparar una actualización, `--casos-previos` si tenés una entrega 02 y `--migracion` si registraste notas previas. El bundle incorpora `funcional/` para el analista y QA. Si el código es 3, revisá qué quedó pendiente. Entregá la carpeta completa a la etapa 01.

Si se pidió una bóveda, exportá el corpus a `DESTINO_VAULT` con `exportar_vault.py`. Agregá referencias explícitas a notas existentes con `--referencia TITULO ARCHIVO`. [Exportación a una bóveda nueva](FORMATO.md#bóveda-de-trabajo)

## 4. Medir y verificar la recuperación

Registrá el corte con `publicar.py medir` cuando el exportador haya escrito el último turno. Si la conversación sigue activa, registrá un corte final después de cerrarla. Ejecutá `diagnosticar.py` para verificar el índice, los MOCs, las relaciones del grafo y la recuperación con el presupuesto de la etapa 01. Si QA proporcionó `PRUEBAS_RECUPERACION`, pasalo con `--pruebas`. Revisá además si las relaciones explican dependencias reales y si las notas cubren los flujos del alcance.

```sh
python v10/00-creacion-segundo-cerebro/scripts/publicar.py medir --id ID_CORRIDA-publicar --archivo "TELEMETRIA_NATIVA"
python v10/00-creacion-segundo-cerebro/scripts/diagnosticar.py procesar --id ID_CORRIDA-diagnostico --corrida ID_CORRIDA --cerebro "ENTREGA_CEREBRO"
```

Entregá `diagnostico.json` y `diagnostico.md` junto con la ruta del bundle. Si publicaste historias, incluí el enlace a la entrada funcional y el resumen de cambios e impacto en casos. El `logs/ID_CORRIDA-diagnostico/log00.md` reúne los archivos y la actividad de la corrida. Consolidá los IDs realmente usados.

Cuando se proporcionen `CONSULTAS_QC`, ejecutá `piloto_qc.py` para medir recuperación de ficha, caso y evidencia en lote e individual. Adjuntá la republicación y los registros de medición y utilidad disponibles. Los controles ausentes se registran como pendientes. [Criterios y comandos del piloto](V3-QC.md#recuperar-y-diagnosticar)

```sh
python v10/00-creacion-segundo-cerebro/scripts/publicar.py consolidar --id ID_CORRIDA-mapa --id ID_CORRIDA-mapa-breve --id ID_CORRIDA-busqueda-01 --id ID_CORRIDA-publicar --id ID_CORRIDA-diagnostico
```
