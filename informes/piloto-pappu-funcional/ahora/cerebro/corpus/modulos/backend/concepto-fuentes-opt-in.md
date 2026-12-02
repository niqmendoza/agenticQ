---
type: "Regla funcional"
title: "Disponibilidad de fuentes"
description: "Regla funcional de backend."
status: "draft"
tags: ["backend", "regla"]
sources:
  - {"id": "codigo-147521e70a82", "title": "backend/src/pappu/main.py · L371-L375", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/main.py · L371-L375"}
  - {"id": "codigo-d45d11cbb52f", "title": "backend/tests/test_health.py · L67-L82", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/tests/test_health.py · L67-L82"}
---

El router de cargas de fuentes depende de source_uploads_enabled, mientras que extracción y biblioteca dependen del flag independiente source_preview_enabled. [^codigo-147521e70a82] [^codigo-d45d11cbb52f]

[^codigo-147521e70a82]: backend/src/pappu/main.py · L371-L375
[^codigo-d45d11cbb52f]: backend/tests/test_health.py · L67-L82
