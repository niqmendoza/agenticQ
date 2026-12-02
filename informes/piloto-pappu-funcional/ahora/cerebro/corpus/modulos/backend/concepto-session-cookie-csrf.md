---
type: "Flujo de aplicación"
title: "Sesión anónima y mutaciones"
description: "Flujo de aplicación de backend."
status: "draft"
tags: ["backend", "flujo"]
sources:
  - {"id": "codigo-02cfb71c1e01", "title": "backend/src/pappu/identity.py · L1092-L1111", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/identity.py · L1092-L1111"}
  - {"id": "codigo-3bc2be944649", "title": "backend/src/pappu/identity.py · L1127-L1133", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/identity.py · L1127-L1133"}
---

GET /api/v1/auth/session devuelve authenticated=false y un CSRF token cuando no hay sesión válida; login y logout validan CSRF antes de mutar. [^codigo-02cfb71c1e01] [^codigo-3bc2be944649]

[^codigo-02cfb71c1e01]: backend/src/pappu/identity.py · L1092-L1111
[^codigo-3bc2be944649]: backend/src/pappu/identity.py · L1127-L1133
