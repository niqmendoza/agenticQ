---
type: "Historia de usuario"
title: "Exportar una presentación"
id_historia: "exportar-presentacion"
sources:
  - {"id": "b952cde89a478cfc", "resource": "fuentes/html-decision-export.md", "title": "html-decision-export L4-L10 · d6e4b02ee823 · QA.md"}
  - {"id": "c6aa274a73f2ca01", "resource": "fuentes/html-decision-formatos.md", "title": "html-decision-formatos L4-L7 · d6e4b02ee823 · QA.md"}
  - {"id": "f4e8a8807cb8772c", "resource": "fuentes/html-contrato.md", "title": "html-contrato L6-L6 · d6e4b02ee823 · docs/PappU/poc-spec.md"}
  - {"id": "9b6a1614d8f3653e", "resource": "fuentes/html-evaluacion.md", "title": "html-evaluacion L7-L7 · d6e4b02ee823 · docs/PappU/evaluation.md"}
  - {"id": "8bb7bcb0bc685430", "resource": "fuentes/html-qa.md", "title": "html-qa L7-L7 · d6e4b02ee823 · docs/PappU/qa-report.md"}
  - {"id": "b43805ad579aff13", "resource": "fuentes/pdf-hoja-ruta.md", "title": "pdf-hoja-ruta L6-L6 · d6e4b02ee823 · docs/PappU/production-roadmap.md"}
---

# Exportar una presentación

Como persona que prepara una presentación, quiero descargar el HTML de la presentación para poder abrirlo sin conexión para presentar el contenido sin depender del editor ni de la red.

* [Ficha QC](../qc/exportar-presentacion.md) - Escenarios y evidencia técnica.

## Criterio descarga-html-explicita

**Estado del esperado** · aprobado
**Dado** · La persona tiene una presentación visible en el editor.
**Cuando** · Invoca explícitamente la exportación HTML.
**Entonces** · El navegador descarga un HTML portable que contiene el estado de la presentación al solicitar la exportación.
**Revisión funcional** · Usuario decisor de producto, confirmación histórica registrada en QA.md
* decision · html-decision-export L4-L10 · d6e4b02ee823 · QA.md [^b952cde89a478cfc]
* decision · html-decision-formatos L4-L7 · d6e4b02ee823 · QA.md [^c6aa274a73f2ca01]

## Criterio html-offline

**Estado del esperado** · propuesto
**Dado** · La persona dispone de la descarga HTML y de una diapositiva de referencia.
**Cuando** · Abre la descarga sin conexión y compara la misma diapositiva.
**Entonces** · El contenido y la geometría coinciden con la referencia, la navegación está disponible y los controles del editor no aparecen.
**Por confirmar** · ¿Con qué tolerancia visual y qué ejemplos de recursos se certifica esta fidelidad?
**Observado** · El reporte histórico registra cobertura unitaria y E2E del HTML explícito y autónomo; la prueba no se repitió en este piloto.
* historia · html-contrato L6-L6 · d6e4b02ee823 · docs/PappU/poc-spec.md [^f4e8a8807cb8772c]
* historia · html-evaluacion L7-L7 · d6e4b02ee823 · docs/PappU/evaluation.md [^9b6a1614d8f3653e]
* observacion · html-qa L7-L7 · d6e4b02ee823 · docs/PappU/qa-report.md [^8bb7bcb0bc685430]

## Criterio pdf-habilitacion

**Estado del esperado** · pendiente
**Dado** · Una persona quiere exportar la misma presentación en PDF.
**Cuando** · Consulta si su entorno admite la exportación PDF.
**Entonces** · Pendiente de confirmación.
**Por confirmar** · ¿Se habilita PDF y por qué canal en este entorno? La hoja de ruta registra un corte aislado apagado por defecto, sin compromiso general de UI.
* manual · pdf-hoja-ruta L6-L6 · d6e4b02ee823 · docs/PappU/production-roadmap.md [^b43805ad579aff13]

[^b952cde89a478cfc]: html-decision-export L4-L10 · d6e4b02ee823 · QA.md
[^c6aa274a73f2ca01]: html-decision-formatos L4-L7 · d6e4b02ee823 · QA.md
[^f4e8a8807cb8772c]: html-contrato L6-L6 · d6e4b02ee823 · docs/PappU/poc-spec.md
[^9b6a1614d8f3653e]: html-evaluacion L7-L7 · d6e4b02ee823 · docs/PappU/evaluation.md
[^8bb7bcb0bc685430]: html-qa L7-L7 · d6e4b02ee823 · docs/PappU/qa-report.md
[^b43805ad579aff13]: pdf-hoja-ruta L6-L6 · d6e4b02ee823 · docs/PappU/production-roadmap.md
