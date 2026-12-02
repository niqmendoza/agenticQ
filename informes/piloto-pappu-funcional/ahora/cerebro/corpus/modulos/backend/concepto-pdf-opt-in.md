---
type: "Regla funcional"
title: "Disponibilidad de exportación PDF"
description: "Regla funcional de backend."
status: "draft"
tags: ["backend", "regla"]
sources:
  - {"id": "codigo-8227eacbb707", "title": "backend/src/pappu/main.py · L369-L370", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/main.py · L369-L370"}
  - {"id": "codigo-d45d11cbb52f", "title": "backend/tests/test_health.py · L67-L82", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/tests/test_health.py · L67-L82"}
---

Las rutas de exportación PDF solo se registran cuando pdf_export_enabled está activo; la prueba confirma ausencia por defecto y presencia al activarlo. [^codigo-8227eacbb707] [^codigo-d45d11cbb52f]

[^codigo-8227eacbb707]: backend/src/pappu/main.py · L369-L370
[^codigo-d45d11cbb52f]: backend/tests/test_health.py · L67-L82
