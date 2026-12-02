---
type: "Regla funcional"
title: "Disponibilidad de MFA administrativo"
description: "Regla funcional de backend."
status: "draft"
tags: ["backend", "regla"]
sources:
  - {"id": "codigo-eb4c1f5b54b5", "title": "backend/src/pappu/main.py · L405-L409", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/main.py · L405-L409"}
  - {"id": "codigo-7e38934da19a", "title": "backend/src/pappu/identity.py · L1180-L1199", "resource": "Repositorio Git local, commit d6e4b02ee8235702a91c7a6ce17a5324719eb01d, backend/src/pappu/identity.py · L1180-L1199"}
---

La configuración pública informa admin_mfa desde auth_admin_mfa_enabled; el API incluye rutas de estado, enrollment, verificación y códigos de recuperación. [^codigo-eb4c1f5b54b5] [^codigo-7e38934da19a]

[^codigo-eb4c1f5b54b5]: backend/src/pappu/main.py · L405-L409
[^codigo-7e38934da19a]: backend/src/pappu/identity.py · L1180-L1199
