---
type: "Flujo de aplicación"
title: "Guardar y reabrir una presentación"
description: "Relacionar la edición con un guardado confirmado."
status: "draft"
tags: ["edicion", "flujo"]
qa_estado: "vigente"
qa_concepto: "producto/guardar-reabrir"
sources:
  - {"id": "codigo-a5fa9c00420d", "title": "docs/PappU/project-persistence.md · L63-L69", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, docs/PappU/project-persistence.md · L63-L69"}
---

**Estado del conocimiento** · Comportamiento documentado en el commit.

El título editado vuelve a aparecer; el guardado se confirma después de la respuesta del servidor. [^codigo-a5fa9c00420d]

[^codigo-a5fa9c00420d]: docs/PappU/project-persistence.md · L63-L69

## Referenciado por

* Recibe «usa» de [Consultar biblioteca de fuentes del proyecto](concepto-consultar-biblioteca-fuentes.md) — La biblioteca se consulta en el contexto de una presentación guardada.
* Recibe «consume» de [Exportar una presentación a HTML](concepto-exportar-presentacion.md) — El título guardado puede reaparecer en la presentación que se exporta.
