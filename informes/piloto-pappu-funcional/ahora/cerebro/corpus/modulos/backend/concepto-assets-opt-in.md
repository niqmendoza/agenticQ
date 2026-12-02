---
type: "Regla funcional"
title: "Disponibilidad de assets y templates"
description: "Regla funcional de backend."
status: "draft"
tags: ["backend", "regla"]
sources:
  - {"id": "codigo-525b09cf621d", "title": "backend/src/pappu/assets.py · L1679-L1688", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/assets.py · L1679-L1688"}
  - {"id": "codigo-b77687f56a9d", "title": "backend/src/pappu/main.py · L367-L370", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/main.py · L367-L370"}
---

GET /api/v1/asset-capabilities y GET /api/v1/presentation-template-capabilities existen cuando se monta el router de assets; los tests verifican que sus rutas se publican con asset_uploads_enabled. [^codigo-525b09cf621d] [^codigo-b77687f56a9d]

[^codigo-525b09cf621d]: backend/src/pappu/assets.py · L1679-L1688
[^codigo-b77687f56a9d]: backend/src/pappu/main.py · L367-L370
