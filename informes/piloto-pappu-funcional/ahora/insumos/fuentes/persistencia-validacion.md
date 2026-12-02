Origen Git: docs/PappU/project-persistence.md · líneas 94–96
Commit: d6e4b02ee8235702a91c7a6ce17a5324719eb01d

Revisión visual: dashboard vacío y aviso de conflicto a 1600/390 px inspeccionados; los controles nuevos caben en 390 px, comprobado también por E2E. El canvas/editor conserva un ancho mínimo heredado de 640 px: **no se acredita un editor móvil completo**. Sus ajustes y la matriz de accesibilidad permanecen en TEST-009.

Casos verificados: propietario/admin/organizaciones aislados; dos escrituras sobre la misma base producen un ganador y un conflicto; reintento de creación concurrente o respuesta perdida no duplica revisión; clave reutilizada con otro contenido/proyecto rechazada; validaciones rechazadas conservan documento/historial; límites de body, CSRF y cuenta temporal; borrador/diagnóstico preservados al seguir editando; salida y recarga explícitas; guardar/abrir desde otra sesión; legacy intacto.
