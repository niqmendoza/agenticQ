Origen Git: docs/PappU/project-persistence.md · líneas 61–69
Commit: d6e4b02ee8235702a91c7a6ce17a5324719eb01d

## Criterios de aceptación

- Crear, editar, recargar y abrir una presentación desde otra sesión de la misma cuenta.
- Aislamiento entre cuentas y organizaciones, incluido administrador sin propiedad.
- Revisiones/recibos atómicos, carreras y reintentos sin doble efecto.
- Red caída o conflicto visibles; no afirmar guardado antes del recibo ni sobrescribir borradores.
- Navegación/cierre con cambios pendientes protegido; preservar undo/redo local.
- Migración explícita repetible, sin modificar usuarios ni borrar volúmenes.
- Unitarias, integración API/PostgreSQL y navegador; revisión independiente antes de cerrar tareas.
