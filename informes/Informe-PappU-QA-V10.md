# Piloto de PappU con QA agentizada V10

**26 de noviembre de 2026 · Docker local · 23:06 en Buenos Aires**

**Los 36 casos ejecutados aprobaron.** El dictamen del encargo es inconcluso porque 27 de los 62 recorridos todavía carecen de un caso ejecutable. V10 resolvió los cinco bloqueos de interfaz de V9 y redujo de 64,931 s a 16,342 s el tiempo acumulado de los mismos 33 casos. Cada caso se ejecutó una vez.

## Comparación con V9

| Indicador | V9 | V10 |
|---|---:|---:|
| Casos aprobados en los mismos 33 IDs | 28/33 | 33/33 |
| Casos UI aprobados | 11/16 | 16/16 |
| Casos bloqueados por HTTP 429 en login | 5 | 0 |
| Tiempo acumulado de los mismos 33 casos | 64,931 s | 16,342 s |
| Tiempo acumulado de los 16 casos UI | 62,117 s | 13,731 s |
| Tiempo del comando 03 con sus artefactos | 65,756 s | 18,879 s |
| Recorridos aprobados sobre el alcance original | 27/59 | 32/59 |
| Recorridos aprobados sobre el alcance de cada corrida | 27/59 | 35/62 |
| Tokens nativos de la conversación | Sin medición | Sin medición |

La reducción observada fue de **74,8%** en los mismos IDs, **77,9%** en la suma de tiempos UI y **71,3%** en el comando 03 completo, que en V10 incluyó tres casos más. Los dos pilotos usaron los mismos digests de las imágenes web y API. V10 adaptó el diseño para reutilizar sesión, ajustó rutas de inicio y fortaleció el oráculo de la descarga. La comparación tiene una corrida por versión. En V9, los cinco bloqueos acumularon 48,963 s. [Informe V9](Informe-PappU-QA-V9.md) · [Dictamen V10](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/dictamen.json)

## Qué hizo cada etapa

| Etapa | Resultado | Evidencia |
|---|---|---|
| **00 · Crear el segundo cerebro** | Indexó 346 archivos de Git en siete módulos, aplicó 123 redacciones heurísticas y publicó 78 conceptos de QA en OKF 0.2. Tres módulos aportaron hechos y quedaron ocho pendientes documentales o de alcance. | [Bundle](../v10/00-creacion-segundo-cerebro/salidas/pappu-v10-publicado/corpus/index.md) · [Diagnóstico](../v10/00-creacion-segundo-cerebro/salidas/pappu-v10-diagnostico/diagnostico.json) · [Log 00](../v10/00-creacion-segundo-cerebro/logs/log00.md) |
| **01 · Analizar** | Cerró reglas citables para 62 recorridos. El contexto inicial devolvió 13 extractos y contenía 11 afirmaciones esperadas. Incorporó los 51 rangos faltantes en una ampliación por ruta y línea. | [Reglas](../v10/01-analisis/salidas/pappu-v10-analisis/reglas.json) · [Log 01](../v10/01-analisis/logs/log01.md) |
| **02 · Diseñar** | Publicó 36 casos ejecutables y 27 pendientes. El CSV conservó las 13 columnas del contrato actual de QA y tuvo 93 filas de datos. Generó una presentación sintética de seis diapositivas con un marcador para verificar el contenido de la exportación. | [CSV](../v10/02-casos/salidas/pappu-v10-casos/casos-qa.csv) · [Pendientes](../v10/02-casos/salidas/pappu-v10-casos/pendientes-detalle.json) · [Log 02](../v10/02-casos/logs/log02.md) |
| **03 · Ejecutar** | Ejecutó 20 casos API y 16 UI. Aprobaron 77 criterios, 53 API y 24 UI. Publicó evidencia por caso, dictamen, HTML, JUnit y ZIP. | [Dictamen](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/dictamen.json) · [HTML](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/resultados/reporte%20gerencial.html) · [JUnit](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/resultados/junit.xml) · [Log 03](../v10/03-ejecuciones/logs/log03.md) |

## Interfaz y API

El preflight funcional tardó **911 ms**. Su sesión abasteció a 13 casos UI en contextos separados. Login y logout hicieron sus propios ingresos. El caso de recuperación abrió el formulario de forma anónima. El contenedor de API registró **tres `POST /api/v1/auth/login` con HTTP 200** en la ventana de ejecución. El ingreso usado para preparar la presentación ocurrió antes de esa ventana. [Correlación HTTP](../v10/03-ejecuciones/logs/pappu-v10-ejecucion/0173c7597ca1447590efe15bff84bba5/login-correlacion.json)

| Caso UI antes bloqueado | Resultado comprobado en V10 |
|---|---|
| `UI-SOURCES` | Abrió la biblioteca privada de fuentes del proyecto. |
| `UI-TEMPLATES` | Llegó a la pestaña de plantillas y verificó su encabezado. |
| `UI-MEETINGS` | Abrió el formulario de reporte y comprobó el control de transcripción. |
| `UI-ADMIN-USERS` | Abrió la administración y comprobó formulario y listado. |
| `UI-BRANDING` | Llegó a Identidad de marca y comprobó la sección. |

También se verificaron el guardado en servidor del título editado, el avance de diapositiva, el cierre de sesión con HTTP 204 y el contenido del HTML descargado. La descarga tuvo 157.206 bytes y contenía el marcador sintético. [Evidencia de exportación](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/resultados/evidencias/UI-EXPORT-e7a7bac8874d4ed7adf3d55936c55feb.md)

Los 20 casos API hicieron **17 GET distintos**. Dieciséis corresponden a las 71 operaciones del contrato desplegado y el restante es el propio documento OpenAPI. Se sumaron tres lecturas anónimas protegidas de detalle de proyecto, datasets y reportes de reuniones. En las tres se verificaron HTTP 401 y el código `authentication_required`. [OpenAPI del despliegue](../v10/02-casos/entradas/pappu-v10/openapi-desplegado.json) · [Casos publicados](../v10/02-casos/salidas/pappu-v10-casos/casos.json)

## Estructura, consumo y repetibilidad

- El bundle tiene **95 Markdown**, incluidos 86 documentos OKF tipados y 78 conceptos de QA dentro de ese conjunto. El índice resuelve 225 enlaces, con cero enlaces sin resolver, cero incidencias estructurales y cero conceptos fuera de las rutas del índice. La republicación desde el mismo commit reutilizó los 78 conceptos y dio el mismo SHA-256 para cada uno de los 95 archivos. [Reproducibilidad](../v10/00-creacion-segundo-cerebro/logs/pappu-v10-diagnostico/5517c33415404ed6988bdb289753ce3f/reproducibilidad.json)
- Las **12 consultas QA dirigidas** recuperaron su concepto esperado tanto individualmente como en lote. El lote ocupó 15.934 de los 16.000 caracteres y dejó 78 candidatos pendientes de expansión. Las sondas representaron 12 de los 62 recorridos. La recuperación inicial del encargo amplio encontró 11 de las 62 afirmaciones y necesitó incorporar el resto por rango.
- Los cinco paquetes verificados entregaron **58.537 caracteres estructurados** sobre 5.055.515 caracteres de texto elegible indexado. Contenían 127 fragmentos y tres repeticiones exactas por 687 caracteres. Cuatro paquetes se recortaron según su límite. Los dos más grandes concentraron cerca del **74%** de los caracteres publicados.
- Los contadores nativos quedaron en `null` en V9 y V10. El piloto V10 usó Codex y tres subagentes Luna para fichas de backend, diseño API y diseño UI, con auditorías independientes. La eficiencia demostrada corresponde a la ejecución. Los caracteres miden el material publicado por los scripts. El ahorro en tokens queda por medir con telemetría y modelo equivalente. [Datos de consumo y recuperación](../v10/00-creacion-segundo-cerebro/salidas/pappu-v10-diagnostico/diagnostico.json)

La etapa 00 partió del commit `d6e4b02ee823` del checkout PappU del escritorio. Se reutilizó el alcance y los oráculos de V9 como punto de partida y se validaron las citas en ese commit. Los agentes agregaron evidencia del código y los tres recorridos extra. La republicación prueba que el pipeline escribe el mismo corpus con las mismas fichas. La capacidad de generar un corpus desde un repositorio sin documentación previa queda por evaluar.

## Cobertura pendiente

| Causa registrada en el diseño | Recorridos |
|---|---:|
| Capacidad del runner | 14 |
| Fixture o limpieza | 6 |
| Capacidad del entorno | 6 |
| Prioridad | 1 |

El límite del runner más repetido fue la falta de un canal API autenticado por cookie y CSRF para las escrituras. Las cargas requieren un alcance explícito de MinIO y limpieza de objetos. Inferencia y análisis de reuniones requieren fixtures de trabajos con cierre comprobable. La configuración pública informó que PDF y MFA administrativo estaban deshabilitados. Los ciclos completos de recuperación, altas y suspensiones de usuarios, y Swagger interactivo tienen requisitos propios. [Motivos por recorrido](../v10/02-casos/salidas/pappu-v10-casos/pendientes-detalle.json)

## Mejoras priorizadas

1. **Pasar a 01 un mapa de recorrido a concepto.** Incluir IDs y alias como «guardado», «revisiones» y «planificación» para recuperar directamente los conceptos cuyo recorrido ya conocemos. En este piloto esa correspondencia permitió incorporar los 51 rangos faltantes en lote.
2. **Medir recuperación por familias y empezar con paquetes chicos.** Los dos paquetes más grandes concentran la oportunidad principal de reducir contexto. Las sondas por familia permiten medir la cobertura más allá de las 12 consultas del diagnóstico.
3. **Validar las fichas antes del ensamblado.** La primera publicación devolvió código 2 porque un lote de pendientes usó objetos y el contrato requiere cadenas. Una validación previa por módulo ahorraría una ronda de corrección.
4. **Habilitar sesión HTTP efímera por cookie y CSRF.** Priorizar lecturas autenticadas de perfil y proyectos con un actor QA. Agregar después fixtures para almacenamiento y trabajos de IA con limpieza verificable.
5. **Comparar tokens con telemetría nativa.** Repetir el mismo commit y alcance con el mismo modelo. Registrar también cobertura recuperada y casos ejecutados para interpretar cualquier diferencia de consumo.

## Aislamiento y artefactos

Se usó una organización QA desechable, dos cuentas sintéticas y una presentación. La fixture oficial comprobó por lectura de PostgreSQL local que la organización ya no existía al finalizar y retiró las credenciales efímeras. Los servicios iniciados para el piloto volvieron a su estado inicial tras la limpieza. [Recibo de limpieza](../v10/03-ejecuciones/entradas/pappu-v10/limpieza-fixture.json)

[ZIP de resultados](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/resultados.zip) · [Diagnóstico legible de creación](../v10/00-creacion-segundo-cerebro/salidas/pappu-v10-diagnostico/diagnostico.md) · [Informe final del runner](../v10/03-ejecuciones/salidas/pappu-v10-ejecucion/resultados/informe%20final.md)
