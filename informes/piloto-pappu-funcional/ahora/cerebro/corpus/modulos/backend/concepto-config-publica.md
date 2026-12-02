---
type: "Interfaz"
title: "Configuración pública"
description: "Interfaz de backend."
status: "draft"
tags: ["backend", "interfaz"]
sources:
  - {"id": "codigo-cec9abc03030", "title": "backend/src/pappu/main.py · L400-L418", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/main.py · L400-L418"}
---

GET /api/config publica los flags de autenticación, recuperación, MFA, persistencia, uploads de assets, preview de fuentes, reuniones e IA; no declara flags de PDF ni de carga de fuentes. [^codigo-cec9abc03030]

[^codigo-cec9abc03030]: backend/src/pappu/main.py · L400-L418
