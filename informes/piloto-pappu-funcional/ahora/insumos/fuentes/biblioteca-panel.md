Origen Git: docs/PappU/source-library-contract.md · líneas 23–25
Commit: d6e4b02ee8235702a91c7a6ce17a5324719eb01d

`0018_source_library` continúa la única cadena `0015_admin_mfa → 0016_pdf_exports → 0017_source_extractions → 0018_source_library`. Agrega revisión de selección a `projects`, filas seleccionadas con FK a proyecto/versión/job y recibos idempotentes; no escribe `PresentationDocument.sources` de la POC. Readiness de persistencia falla cerrado antes de 0018 porque el ORM de proyectos consulta la nueva columna.

Un corte frontend aislado (Q-068) incorpora tab de biblioteca cuando `/api/config.features.source_preview=true`, reconsulta catálogo/selección al abrir y tras recarga, y permite preview textual y selección revisionada. El panel no implementa la subida de fuentes ni revocación del asset; el botón «Quitar» sólo retira el pin de selección. Incorporación al contexto de IA, ClamAV real con firmas verificadas, OCR y producción siguen pendientes. `SOURCE_PREVIEW_ENABLED` permanece apagado por defecto y prohibido en `APP_ENV=production`; no marcar `RAG-001/002/004` cerrado con este contrato.
