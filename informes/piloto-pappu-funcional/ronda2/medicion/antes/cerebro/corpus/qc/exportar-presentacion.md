---
type: "Flujo QC"
title: "Exportar una presentación a HTML"
description: "Conservar el contenido visible al compartirlo fuera del editor."
status: "draft"
qa_flujo: "exportar-presentacion"
qa_revision: "borrador"
sources:
  - {"id": "resultado-observable:contrato", "resource": "Git d6e4b02ee8235702a91c7a6ce17a5324719eb01d · docs/PappU/poc-spec.md L19-L19", "title": "contrato"}
---

**Flujo** · exportar-presentacion · borrador

Conservar el contenido visible al compartirlo fuera del editor.
* [producto/exportar-presentacion](../temas/edicion/concepto-exportar-presentacion.md) - Concepto del flujo.

## Caso resultado-observable

Exportar una presentación a HTML

**Tipo · prioridad · capa** · valido · alta · ui
**Actor** · persona editora
**Precondiciones** · Presentación sintética de dos diapositivas con marcadores distintos.
**Configuración** · Sin condiciones declaradas.
**Datos sintéticos** · Sin condiciones declaradas.
**Acción** · Exportar una presentación con dos diapositivas y abrir el HTML con la red desactivada.
**Resultado observable** · Se leen los marcadores del documento y se puede navegar entre las dos diapositivas sin conexión. [^resultado-observable:contrato]
**Prueba** · candidato
**Ejecución** · no-ejecutado

[^resultado-observable:contrato]: contrato · docs/PappU/poc-spec.md L19-L19 · descargar HTML autónomo
