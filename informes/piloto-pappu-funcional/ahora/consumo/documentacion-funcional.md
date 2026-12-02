# PappU · Documentación funcional del piloto

**Alcance** · Guardar y reabrir una presentación, exportarla y consultar la biblioteca de fuentes. La documentación deriva del segundo cerebro publicado para el commit `d6e4b02ee8235702a91c7a6ce17a5324719eb01d`. Los ejemplos del producto que constan como observados corresponden a validaciones históricas.

| Recorrido | Actor y valor | Flujo de uso |
|---|---|---|
| Guardar y reabrir | Como persona propietaria de una presentación, quiero guardar mis cambios para retomarlos desde otra sesión de mi cuenta. | Editar la presentación, esperar la confirmación del guardado, iniciar otra sesión con la misma cuenta y reabrirla. Un guardado interrumpido requiere una señal visible y conservación del cambio pendiente. |
| Exportar | Como persona que prepara una presentación, quiero descargarla en HTML portable para compartir o presentar el estado que elegí. | Abrir la presentación en el editor, invocar «Exportar HTML» explícitamente y comprobar el contenido del archivo descargado. La apertura sin conexión y PDF tienen criterios propios. |
| Consultar la biblioteca | Como persona propietaria de un proyecto, quiero consultar las fuentes y sus vistas previas para elegir qué documentación usar. | Con la capacidad habilitada, abrir la biblioteca, ver las fuentes elegibles y consultar una vista previa disponible. Al recargar, se consultan de nuevo catálogo y selección. |

## DOC-GUA-01 · Recuperar el cambio guardado

- **Estado** · Propuesto.
- **Dado** que tengo una cuenta activa y una presentación editable en un entorno con persistencia habilitada.
- **Cuando** edito un elemento, espero la confirmación y reabro la presentación desde otra sesión de mi cuenta.
- **Entonces** la presentación muestra el cambio confirmado.
- **Observación histórica** · La validación publicada registró la apertura desde otra sesión. Falta confirmar la expectativa y el alcance del entorno del piloto. [Criterio y respaldo](../cerebro/corpus/funcional/guardar-reabrir.md#criterio-reabrir-guardado)

## DOC-GUA-02 · Conservar el cambio si se interrumpe el guardado

- **Estado** · Propuesto.
- **Dado** que hay un cambio sin confirmar en la presentación abierta.
- **Cuando** la conexión se interrumpe antes de recibir la confirmación de guardado.
- **Entonces** el editor informa la incidencia, conserva el cambio pendiente y evita mostrarlo como guardado.
- **Pregunta abierta** · Qué señal visible y qué opción de reintento corresponden. [Criterio y respaldo](../cerebro/corpus/funcional/guardar-reabrir.md#criterio-guardar-interrumpido)

## DOC-EXP-01 · Descargar el estado visible en HTML

- **Estado** · Aprobado en una decisión histórica registrada.
- **Dado** que hay una presentación abierta en el editor con un estado que puedo reconocer.
- **Cuando** selecciono «Exportar HTML».
- **Entonces** el navegador descarga un HTML portable que contiene el estado visible al solicitar la exportación. La decisión de producto indica que la edición por sí sola no dispara una descarga.
- **Verificación en el piloto** · La decisión está documentada. Queda por observar el resultado en el entorno configurado. [Criterio y respaldo Q-022/Q-027](../cerebro/corpus/funcional/exportar-presentacion.md#criterio-descarga-html-explicita)

## DOC-EXP-02 · Abrir y navegar el HTML sin conexión

- **Estado** · Propuesto.
- **Dado** que tengo el archivo descargado y una diapositiva de referencia.
- **Cuando** abro el archivo sin conexión y comparo la misma diapositiva.
- **Entonces** el contenido y la geometría coinciden, la navegación está disponible y los controles de edición quedan fuera de la presentación.
- **Observación histórica** · El reporte citado registra cobertura unitaria y de navegador del HTML autónomo. Queda definir la tolerancia visual y los recursos que debe cubrir el piloto. [Criterio y respaldo](../cerebro/corpus/funcional/exportar-presentacion.md#criterio-html-offline)

## DOC-EXP-03 · Confirmar la disponibilidad de PDF

- **Estado** · Pendiente.
- **Dado** que quiero exportar la misma presentación en PDF.
- **Cuando** consulto las capacidades del entorno.
- **Entonces** el resultado de aceptación queda por confirmar.
- **Pregunta abierta** · Si se habilita PDF y por qué canal en este entorno. La hoja de ruta registra un corte aislado y apagado por defecto. Falta evidencia de disponibilidad en la interfaz del piloto. [Criterio y respaldo](../cerebro/corpus/funcional/exportar-presentacion.md#criterio-pdf-habilitacion)

## DOC-BIB-01 · Consultar la biblioteca y volver a cargarla

- **Estado** · Propuesto.
- **Dado** que soy propietaria del proyecto y está habilitada la capacidad de vista previa.
- **Cuando** abro la biblioteca y recargo la vista.
- **Entonces** la pestaña está disponible y vuelve a consultar catálogo y selección.
- **Pregunta abierta** · Si la capacidad está activa en el entorno y cómo debe observarse la reconsulta durante la prueba. [Criterio y respaldo](../cerebro/corpus/funcional/consultar-biblioteca-fuentes.md#criterio-biblioteca-capacidad-activa)

## DOC-BIB-02 · Mostrar versiones elegibles del proyecto

- **Estado** · Propuesto.
- **Dado** que el proyecto tiene versiones elegibles y otras que aún no están listas.
- **Cuando** consulto el catálogo.
- **Entonces** aparecen las versiones elegibles del proyecto en los formatos documentados. Una página intermedia vacía con una continuación disponible permite seguir consultando.
- **Pregunta abierta** · Si QA cubrirá únicamente el comportamiento visible o también la continuación del catálogo. El contrato menciona PDF textual, DOCX y Markdown listos con atestación `CLEAN`. [Criterio y respaldo](../cerebro/corpus/funcional/consultar-biblioteca-fuentes.md#criterio-catalogo-versiones-elegibles)

## DOC-BIB-03 · Leer la vista previa de la versión elegida

- **Estado** · Propuesto.
- **Dado** que una versión de la biblioteca tiene vista previa textual disponible.
- **Cuando** abro esa vista previa.
- **Entonces** puedo leer el texto de la versión elegida dentro del panel.
- **Pregunta abierta** · Qué fixture y extensión de texto se consideran representativas en este corte. [Criterio y respaldo](../cerebro/corpus/funcional/consultar-biblioteca-fuentes.md#criterio-preview-textual)
