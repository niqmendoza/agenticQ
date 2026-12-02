---
type: "Historia de usuario"
title: "Guardar y reabrir una presentación"
id_historia: "guardar-reabrir"
sources:
  - {"id": "c5548b38c37d00bd", "resource": "fuentes/persistencia.md", "title": "persistencia L4-L7 · d6e4b02ee823 · docs/PappU/project-persistence.md"}
  - {"id": "2480fd56026d0a3b", "resource": "fuentes/persistencia-validacion.md", "title": "persistencia-validacion L6-L6 · d6e4b02ee823 · docs/PappU/project-persistence.md"}
  - {"id": "0982a8932a625d6b", "resource": "fuentes/persistencia.md", "title": "persistencia L8-L10 · d6e4b02ee823 · docs/PappU/project-persistence.md"}
---

# Guardar y reabrir una presentación

Como persona propietaria de una presentación, quiero guardar mis cambios y abrir la presentación desde otra sesión de mi cuenta para retomar el mismo trabajo con la versión confirmada.

* [Ficha QC](../qc/guardar-reabrir.md) - Escenarios y evidencia técnica.

## Criterio reabrir-guardado

**Estado del esperado** · propuesto
**Dado** · La persona tiene una cuenta activa y una presentación editable en un entorno con persistencia habilitada.
**Cuando** · Edita un elemento, espera la confirmación de guardado y abre la presentación desde otra sesión de la misma cuenta.
**Entonces** · La presentación reabierta muestra el cambio confirmado.
**Por confirmar** · ¿El responsable funcional confirma que esta expectativa y el alcance de la demostración se aplican al entorno del piloto?
**Observado** · La nota de validación local documenta guardado y apertura desde otra sesión de la implementación histórica; la prueba no se repitió en este piloto.
* manual · persistencia L4-L7 · d6e4b02ee823 · docs/PappU/project-persistence.md [^c5548b38c37d00bd]
* observacion · persistencia-validacion L6-L6 · d6e4b02ee823 · docs/PappU/project-persistence.md [^2480fd56026d0a3b]

## Criterio guardar-interrumpido

**Estado del esperado** · propuesto
**Dado** · La persona tiene una presentación abierta con un cambio sin confirmar.
**Cuando** · La red se interrumpe antes de que llegue la confirmación del guardado.
**Entonces** · El editor muestra la incidencia, conserva el cambio pendiente y no lo presenta como guardado.
**Por confirmar** · ¿Qué señales visibles y opciones de reintento aprueba el responsable funcional para este corte?
* manual · persistencia L8-L10 · d6e4b02ee823 · docs/PappU/project-persistence.md [^0982a8932a625d6b]

[^c5548b38c37d00bd]: persistencia L4-L7 · d6e4b02ee823 · docs/PappU/project-persistence.md
[^2480fd56026d0a3b]: persistencia-validacion L6-L6 · d6e4b02ee823 · docs/PappU/project-persistence.md
[^0982a8932a625d6b]: persistencia L8-L10 · d6e4b02ee823 · docs/PappU/project-persistence.md
