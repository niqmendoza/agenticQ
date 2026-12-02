# PappU · Casos derivados de la documentación funcional

Los resultados esperados de este catálogo se derivaron de la [documentación funcional generada](documentacion-funcional.md). Todos los casos quedan sin ejecutar. «Respaldado» indica que hay una decisión funcional citada. «Candidato» indica que falta validar el criterio o alguna condición con el responsable. «Bloqueado» indica que todavía no se puede definir un esperado de aceptación.

## PAPU-GUA-01 · Reabrir la presentación desde otra sesión propia

**Estado** · Candidato. [DOC-GUA-01](documentacion-funcional.md#doc-gua-01--recuperar-el-cambio-guardado)

**Preparación** · Cuenta de QA, entorno con persistencia habilitada y presentación descartable `QA-GUA-01`. Preparar dos sesiones nuevas de la misma cuenta.

| Paso | Acción | Resultado observable propuesto |
|---|---|---|
| 1 | En la primera sesión, editar el texto de la primera diapositiva a `GUA-01-REV-B` y usar el flujo de guardado. | El editor informa la confirmación del guardado. |
| 2 | En una segunda sesión de la misma cuenta, reabrir la misma presentación. | La primera diapositiva muestra `GUA-01-REV-B`. |

## PAPU-GUA-02 · Interrumpir un guardado pendiente

**Estado** · Candidato. [DOC-GUA-02](documentacion-funcional.md#doc-gua-02--conservar-el-cambio-si-se-interrumpe-el-guardado)

**Preparación** · Presentación descartable `QA-GUA-02` con un cambio local sin confirmar, `GUA-02-PENDIENTE`. Usar un entorno de QA capaz de interrumpir el intento antes de la confirmación.

| Paso | Acción | Resultado observable propuesto |
|---|---|---|
| 1 | Interrumpir la conexión del navegador antes de que llegue la confirmación del cambio. | El editor indica la incidencia y no muestra el cambio como guardado. |
| 2 | Inspeccionar la misma presentación sin recargarla. | `GUA-02-PENDIENTE` sigue visible. |

El texto exacto de la señal y la forma de reintentar quedan por confirmar.

## PAPU-EXP-01 · Descargar el estado elegido en HTML

**Estado** · Respaldado para diseño manual. [DOC-EXP-01](documentacion-funcional.md#doc-exp-01--descargar-el-estado-visible-en-html)

**Preparación** · Abrir en el editor una presentación descartable. Dejar visible el marcador `QA-EXPORT-HOY-041`. Anotar si ya hay descargas previas antes de editar.

| Paso | Acción | Resultado observable respaldado |
|---|---|---|
| 1 | Verificar el marcador visible y preparar la comprobación de nuevas descargas del navegador. | El editor muestra `QA-EXPORT-HOY-041`. Editar por sí solo no genera una descarga del producto. |
| 2 | Seleccionar explícitamente «Exportar HTML». | Aparece una nueva descarga de un archivo HTML. |
| 3 | Abrir el archivo y buscar el marcador de la presentación. | El contenido muestra `QA-EXPORT-HOY-041`, correspondiente al estado seleccionado para exportar. |

## PAPU-EXP-02 · Abrir el HTML sin conexión

**Estado** · Candidato. [DOC-EXP-02](documentacion-funcional.md#doc-exp-02--abrir-y-navegar-el-html-sin-conexión)

**Preparación** · HTML descargado de una presentación sintética con dos diapositivas y marcadores `EXP-02-A` y `EXP-02-B`. Guardar una referencia de la diapositiva A y su geometría acordada.

| Paso | Acción | Resultado observable propuesto |
|---|---|---|
| 1 | Desconectar la sesión de comprobación y abrir el HTML local. | Se muestra `EXP-02-A` y el contenido coincide con la referencia. La geometría se compara con la tolerancia pendiente de acordar. |
| 2 | Usar la navegación del archivo, sin salir del modo offline. | Se puede pasar a la diapositiva `EXP-02-B` sin controles de edición. |

## PAPU-EXP-03 · Determinar si PDF entra en la prueba

**Estado** · Bloqueado. [DOC-EXP-03](documentacion-funcional.md#doc-exp-03--confirmar-la-disponibilidad-de-pdf)

**Preparación** · Definir el entorno del piloto y la misma presentación sintética de exportación.

1. Consultar con quien opera el entorno si PDF está habilitado, para qué versión y por qué canal.
2. Registrar la decisión como insumo del diseño. El resultado esperado y los pasos de exportación PDF se completan cuando ese soporte esté confirmado.

## PAPU-BIB-01 · Reabrir la biblioteca con la capacidad activa

**Estado** · Candidato. [DOC-BIB-01](documentacion-funcional.md#doc-bib-01--consultar-la-biblioteca-y-volver-a-cargarla)

**Preparación** · Proyecto descartable `QA-BIB-01` de la persona de QA, capacidad de vista previa habilitada y datos sintéticos para catálogo y selección.

| Paso | Acción | Resultado observable propuesto |
|---|---|---|
| 1 | Abrir la biblioteca del proyecto. | La pestaña está disponible. |
| 2 | Recargar la vista y abrir la biblioteca. | La pestaña sigue disponible y se vuelve a consultar catálogo y selección según la señal de verificación que se acuerde. |

## PAPU-BIB-02 · Pasar por una página intermedia sin fuentes elegibles

**Estado** · Candidato. [DOC-BIB-02](documentacion-funcional.md#doc-bib-02--mostrar-versiones-elegibles-del-proyecto)

**Preparación** · Proyecto `QA-BIB-02` con `bib-lista.md` elegible y `bib-pendiente.md` aún sin estado listo. Para probar la continuación, usar datos de QA aprobados que formen una página vacía intermedia y dejen una versión elegible en la siguiente.

| Paso | Acción | Resultado observable propuesto |
|---|---|---|
| 1 | Abrir la biblioteca y consultar el catálogo. | Aparece `bib-lista.md`. `bib-pendiente.md` queda fuera de las fuentes elegibles. |
| 2 | Recorrer el listado con el fixture de página intermedia vacía. | Si hay una continuación, se puede llegar a la versión elegible de la página siguiente. |

La capa y los recursos con los que se observará la continuación quedan por acordar.

## PAPU-BIB-03 · Leer la vista previa de un archivo sintético

**Estado** · Candidato. [DOC-BIB-03](documentacion-funcional.md#doc-bib-03--leer-la-vista-previa-de-la-versión-elegida)

**Preparación** · Dos versiones de biblioteca con vistas previas de QA y marcadores diferentes. Usar `FUENTE-ALFA` para la seleccionada y `FUENTE-BETA` para la otra.

| Paso | Acción | Resultado observable propuesto |
|---|---|---|
| 1 | Seleccionar dentro de la biblioteca la versión que contiene `FUENTE-ALFA` y abrir su vista previa. | El panel muestra `FUENTE-ALFA`, correspondiente a la versión elegida. |

## Resumen de diseño

Ocho casos manuales vinculados a ocho criterios del documento. Hay un caso respaldado, seis candidatos y un caso bloqueado. Los marcadores y nombres de fixtures son datos sintéticos de diseño. Para automatizar la prueba HTML quedan por confirmar la URL, una presentación controlada, la sesión de QA y el selector operativo del control de exportación.
