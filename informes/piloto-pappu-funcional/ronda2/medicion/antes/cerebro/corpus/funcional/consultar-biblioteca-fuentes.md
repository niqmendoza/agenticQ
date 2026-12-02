---
type: "Historia de usuario"
title: "Consultar la biblioteca de fuentes de un proyecto"
id_historia: "consultar-biblioteca-fuentes"
sources:
  - {"id": "30793aa58cc7e8c2", "resource": "fuentes/biblioteca-panel.md", "title": "biblioteca-panel L6-L6 · d6e4b02ee823 · docs/PappU/source-library-contract.md"}
  - {"id": "216f458660cb9f01", "resource": "fuentes/biblioteca-catalogo.md", "title": "biblioteca-catalogo L6-L11 · d6e4b02ee823 · docs/PappU/source-library-contract.md"}
  - {"id": "725616ad4da7a8d3", "resource": "fuentes/biblioteca-catalogo.md", "title": "biblioteca-catalogo L16-L16 · d6e4b02ee823 · docs/PappU/source-library-contract.md"}
---

# Consultar la biblioteca de fuentes de un proyecto

Como persona propietaria del proyecto, quiero consultar las fuentes disponibles y los previews cuando estén listos para identificar qué documentación puedo utilizar para el proyecto.

* [Ficha QC](../qc/consultar-biblioteca-fuentes.md) - Escenarios y evidencia técnica.

## Criterio biblioteca-capacidad-activa

**Estado del esperado** · propuesto
**Dado** · La persona es propietaria de un proyecto y el entorno ofrece la capacidad de vista previa de fuentes.
**Cuando** · Abre la biblioteca del proyecto y vuelve a cargar la vista.
**Entonces** · La pestaña está disponible y la vista vuelve a consultar catálogo y selección.
**Por confirmar** · ¿Este entorno tiene habilitada la capacidad y qué configuración controla su disponibilidad para el piloto?
* manual · biblioteca-panel L6-L6 · d6e4b02ee823 · docs/PappU/source-library-contract.md [^30793aa58cc7e8c2]

## Criterio catalogo-versiones-elegibles

**Estado del esperado** · propuesto
**Dado** · El proyecto tiene versiones elegibles y otras sin estado listo.
**Cuando** · La persona consulta el catálogo de fuentes del proyecto.
**Entonces** · El catálogo muestra las versiones elegibles del proyecto en los formatos documentados; una página vacía no finaliza el listado mientras exista una continuación.
**Por confirmar** · ¿El caso manual debe verificar el catálogo visible y también la paginación en la interfaz?
* manual · biblioteca-catalogo L6-L11 · d6e4b02ee823 · docs/PappU/source-library-contract.md [^216f458660cb9f01]
* manual · biblioteca-catalogo L16-L16 · d6e4b02ee823 · docs/PappU/source-library-contract.md [^725616ad4da7a8d3]

## Criterio preview-textual

**Estado del esperado** · propuesto
**Dado** · La persona consulta una versión que tiene vista previa textual disponible.
**Cuando** · Abre la vista previa dentro de la biblioteca.
**Entonces** · La persona puede leer el texto de la versión elegida en el panel.
**Por confirmar** · ¿Qué fixture y tamaño de texto se consideran representativos para la aceptación de este corte?
* manual · biblioteca-panel L6-L6 · d6e4b02ee823 · docs/PappU/source-library-contract.md [^30793aa58cc7e8c2]

[^30793aa58cc7e8c2]: biblioteca-panel L6-L6 · d6e4b02ee823 · docs/PappU/source-library-contract.md
[^216f458660cb9f01]: biblioteca-catalogo L6-L11 · d6e4b02ee823 · docs/PappU/source-library-contract.md
[^725616ad4da7a8d3]: biblioteca-catalogo L16-L16 · d6e4b02ee823 · docs/PappU/source-library-contract.md
