---
type: "Flujo QC"
title: "Guardar y reabrir una presentación"
description: "Relacionar la edición con un guardado confirmado."
status: "draft"
qa_flujo: "guardar-reabrir"
qa_revision: "borrador"
sources:
  - {"id": "resultado-observable:contrato", "resource": "Git d6e4b02ee8235702a91c7a6ce17a5324719eb01d · docs/PappU/project-persistence.md L63-L69", "title": "contrato"}
---

**Flujo** · guardar-reabrir · borrador

Relacionar la edición con un guardado confirmado.
* [producto/guardar-reabrir](../temas/edicion/concepto-guardar-reabrir.md) - Concepto del flujo.

## Caso resultado-observable

Guardar y reabrir una presentación

**Tipo · prioridad · capa** · valido · alta · ui
**Actor** · persona propietaria de la presentación
**Precondiciones** · Presentación sintética editable previamente creada.
**Configuración** · Sin condiciones declaradas.
**Datos sintéticos** · Sin condiciones declaradas.
**Acción** · Editar un título, guardar y reabrir desde otra sesión de la misma cuenta.
**Resultado observable** · El título editado vuelve a aparecer; el guardado se confirma después de la respuesta del servidor. [^resultado-observable:contrato]
**Prueba** · candidato
**Ejecución** · no-ejecutado

[^resultado-observable:contrato]: contrato · docs/PappU/project-persistence.md L63-L69 · abrir una presentación desde otra sesión
