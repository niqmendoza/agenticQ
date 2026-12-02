---
type: "Regla funcional"
title: "Usuarios de administración"
description: "Regla funcional de backend."
status: "draft"
tags: ["backend", "regla"]
sources:
  - {"id": "codigo-e7155d6fba3b", "title": "backend/src/pappu/identity.py · L1248-L1259", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/identity.py · L1248-L1259"}
---

GET /api/v1/admin/users requiere principal admin y limita los resultados a la organización del principal. [^codigo-e7155d6fba3b]

[^codigo-e7155d6fba3b]: backend/src/pappu/identity.py · L1248-L1259
