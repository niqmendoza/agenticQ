---
type: "Regla funcional"
title: "Perfil autenticado"
description: "Regla funcional de backend."
status: "draft"
tags: ["backend", "regla"]
sources:
  - {"id": "codigo-048597722c96", "title": "backend/src/pappu/identity.py · L1231-L1234", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/identity.py · L1231-L1234"}
---

GET /api/v1/profile obtiene el principal usando la cookie de sesión; la ausencia de identidad válida impide devolver un perfil. [^codigo-048597722c96]

[^codigo-048597722c96]: backend/src/pappu/identity.py · L1231-L1234
