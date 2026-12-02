Origen Git: docs/PappU/source-library-contract.md · líneas 5–17
Commit: d6e4b02ee8235702a91c7a6ce17a5324719eb01d

## API y autoridad

El propietario autenticado del proyecto puede usar estas rutas cuando `SOURCE_PREVIEW_ENABLED=true`:

| Ruta | Resultado |
| --- | --- |
| `GET /api/v1/projects/{project_id}/sources?limit=20&cursor=...` | Página de versiones PDF textual/DOCX/Markdown `ready` con atestación `CLEAN`, metadatos de archivo y estado/ID de extracción si existe. Orden keyset `(asset_id, version)`, máximo 50 por página. No incluye clave S3, preview textual ni URL firmada. |
| `GET /api/v1/projects/{project_id}/source-selection` | Revisión independiente y selecciones guardadas, cada una `active` u `obsolete`; `update_available` avisa una versión más nueva sin invalidar la anterior. |
| `PUT /api/v1/projects/{project_id}/source-selection` | Sustituye atómicamente el conjunto de hasta 20 fuentes con `{mutation_id, base_revision, sources:[{asset_id,version,extraction_id}]}`. Lista vacía deselecciona. Exige CSRF, propietario, preview `ready` y snapshot `CLEAN`/hash vigentes; 409 por revisión o mutación incompatible, 422 por fuente no elegible. |

La selección fija `(asset_id, version, extraction_id)`; no apunta implícitamente a `current_version`. Una versión nueva sólo muestra aviso de actualización. Una fuente seleccionada pasa a `obsolete` si se pierde su scope, atestación, hash, estado `ready` o preview válido. El GET vuelve a comprobar todo; futuros consumidores RAG deberán reautorizar y usar únicamente selecciones activas, nunca confiar en el estado calculado anteriormente. El backend actual sólo permite al dueño; el rol admin de otra cuenta no abre el proyecto. La revisión de selección es distinta de la revisión y los snapshots del deck. El replay idéntico de una mutación devuelve su recibo original incluso después de revisiones posteriores.

El catálogo filtra elegibilidad completa antes de formar la página, con un máximo de 512 candidatas examinadas por petición. Por eso `items` puede estar vacío mientras `next_cursor` no sea `null`: el cliente debe seguir el cursor hasta que sea `null`, sin interpretar una página vacía como fin del listado. El cursor siempre avanza sobre la última candidata examinada o el último ítem publicado; no hay garantía de snapshot estable entre peticiones si cambian versiones concurrentemente.
