---
type: "Interfaz"
title: "Liveness"
description: "Interfaz de backend."
status: "draft"
tags: ["backend", "interfaz"]
sources:
  - {"id": "codigo-3812d03ecdb6", "title": "backend/src/pappu/main.py · L390-L392", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/main.py · L390-L392"}
  - {"id": "codigo-14d31a4e414a", "title": "backend/tests/test_health.py · L28-L34", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/tests/test_health.py · L28-L34"}
---

GET /api/health/live responde con status=alive y la prueba verifica que no consulta readiness. [^codigo-3812d03ecdb6] [^codigo-14d31a4e414a]

[^codigo-3812d03ecdb6]: backend/src/pappu/main.py · L390-L392
[^codigo-14d31a4e414a]: backend/tests/test_health.py · L28-L34
