# QA agentizada · V11

La rama `v11` reúne la versión actual del harness de QA. El paquete operativo está en `v10/`, la ruta usada por los scripts, el ZIP y el piloto de PappU. El flujo incluye creación del segundo cerebro, análisis, diseño y ejecución de pruebas.

[Guía operativa](v10/README.md) · [Descargar el harness](v10/Agentic-QC-V10.zip) · [Reporte gerencial HTML](informes/Reporte-Segundo-Cerebro-QA-Agentizada.html)

## Mejoras de esta rama

| Etapa | Qué incorpora |
| --- | --- |
| **00 · Crear el segundo cerebro** | Publica historias de usuario, criterios de aceptación y fuentes versionadas en el corpus OKF. Separa lo acordado por Producto de lo observado en una versión. Agrupa rangos de evidencia en una consulta y puede vincular criterios aprobados a controles, pasos Playwright y requisitos de datos de prueba. |
| **01 · Analizar** | Recupera por ID o nombre alternativo y comparte un solo extracto entre recorridos que piden el mismo criterio. Registra qué quedó fuera del límite de lectura y pasa los vínculos disponibles a la etapa 02. |
| **02 · Diseñar** | Usa la documentación funcional y reutiliza los vínculos para preparar casos trazables. Genera una suite y un CSV de 12 columnas para Azure Test Plans con `Test Case`, `Pending Revision` y `Functional` como valores predeterminados. |
| **03 · Ejecutar** | Valida la entrega, comprueba el entorno y agrega al dictamen la cobertura por criterio funcional. Permite distinguir los casos preparados de los resultados observados. |
| **Medición** | Compara dos ZIP en copias aisladas con el mismo commit e insumos. Registra cada repetición, las medianas y las huellas necesarias para reproducir el piloto. |

[Formato y ejemplos funcionales](v10/00-creacion-segundo-cerebro/FUNCIONAL.md) · [Inventario de scripts](v10/INVENTARIO-SCRIPTS.md) · [Guía de medición](v10/00-creacion-segundo-cerebro/MEDICION.md#comparar-paquetes-del-harness)

## Estado actual

El ZIP pasó **18 pruebas automatizadas**. En el piloto aislado de PappU se generaron tres historias y ocho casos de prueba. El caso HTML respaldado por una decisión de producto se publicó como suite y como CSV en las cinco repeticiones de la segunda ronda.

| PappU · cinco repeticiones aisladas por versión | Antes | Después |
| --- | ---: | ---: |
| Tiempo mediano de creación | 1.110 ms | 557 ms |
| Tokens del material preparado para crear el segundo cerebro | 17.900 | 3.150 |
| Criterios recuperados en el pedido habitual | 8 de 8 | 8 de 8 |
| Pedidos de información resueltos en la consulta ampliada | 12 de 64 | 56 de 64 |
| Corridas que publicaron el caso HTML | 0 de 5 | 5 de 5 |

Los tokens corresponden al conteo estático del contexto con `o200k_base`. Quedan pendientes la telemetría nativa del modelo, la ejecución del caso HTML contra PappU y una importación en el proyecto de Azure DevOps. Para ejecutar, prepará el entorno de QA, la sesión de prueba y la presentación sintética.

[Informe del piloto funcional](informes/Informe-PappU-Segundo-Cerebro-Funcional.md) · [Comparación de la segunda ronda](informes/Informe-PappU-Segundo-Cerebro-Ronda-2.md) · [Mediciones y huellas](informes/piloto-pappu-funcional/ronda2/medicion/medicion.json)

## Empezar

1. Abrí la [guía del harness](v10/README.md#preparar-el-servidor) y prepará el intérprete.
2. Usá el [prompt de creación](v10/00-creacion-segundo-cerebro/PROMPT.md) para publicar el segundo cerebro. Si ya existe un corpus, empezá en [análisis](v10/01-analisis/PROMPT.md).
3. Pasá cada carpeta de resultados al siguiente agente, primero a [diseño](v10/02-casos/PROMPT.md) y después a [ejecución](v10/03-ejecuciones/PROMPT.md).

## Dónde está cada cosa

| Carpeta | Contenido |
| --- | --- |
| [v10](v10/README.md) | Harness que distribuye esta rama, con scripts, prompts y ejemplos por etapa. |
| [v9](v9/README.md) | Versión anterior con diagnóstico y registros por etapa. |
| [v8](v8/README.md) | Flujo de análisis, casos y ejecución. [Presentación V8](presentacion/QA-agentizada-V8.html) |
| [v6](v6/README.md) | Framework de regresión por aplicación y release. |
| [v5](v5/README.md) | Harness autocontenido para Copilot, con entregas Markdown para Obsidian. |
| [v4](v4/README.md) | Versión anterior del framework y piloto local con PappU. |
| [qa-v3](qa-v3/README.md) | Motor documental, registro de casos y ejecuciones, `log.md`, instrucciones y pruebas de la V3. Versión anterior y sus instrucciones. |
| [docs](docs/README.md) | Proceso de QA, relevamiento, entrevistas y plantillas. |
| [informes](informes/) | Guía visual, mapa e informes del proyecto. Ver [evolución de QA](informes/Reporte-evolucion-QA.html). |
| [scripts](scripts/README.md) | Herramientas del flujo anterior y sus pruebas. |
| [historico](historico/) | Ensayos V1 y V2, evidencias y copias históricas. Se conserva su contenido. |
| [presentacion](presentacion/) | Presentaciones y sus recursos. |
| [qa-process-prototype](qa-process-prototype/README.md) | Prototipo interactivo del proceso. |
| [Plantilla-diagramas](Plantilla-diagramas/) | Plantilla y kit de arquitectura. |

## Material anterior

- [Reporte y documentación V2](historico/Post%20Harness%20V2/README.md): ensayo documental, adaptador RAGFlow y evidencias.
- [Ensayo V1](historico/Post%20Harness/README.md): navegador documental y comparación original.
- [Guía visual anterior](informes/Inicio-QA.html) y [mapa del proceso](informes/Mapa-QA-agentizada.html).
- [Línea de tiempo de QA agentizada](presentacion/Linea-de-tiempo-QA-agentizada.html).

Los informes históricos conservan referencias a las carpetas de trabajo de sus corridas. La evidencia de la comparación actual está disponible junto al [piloto funcional de PappU](informes/piloto-pappu-funcional/). Las credenciales y las sesiones se gestionan en el entorno de QA. [Configuración de credenciales](v10/README.md#credenciales-de-la-vm)
