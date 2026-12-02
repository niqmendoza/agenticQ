---
type: "Módulo de aplicación"
title: "backend"
tags: ["modulo"]
status: "draft"
---

## Conceptos

* [Liveness](/modulos/backend/concepto-health-liveness.md) - Interfaz de backend.
* [Readiness](/modulos/backend/concepto-health-readiness.md) - Regla funcional de backend.
* [Configuración pública](/modulos/backend/concepto-config-publica.md) - Interfaz de backend.
* [OpenAPI de desarrollo](/modulos/backend/concepto-openapi-dev.md) - Regla funcional de backend.
* [Sesión anónima y mutaciones](/modulos/backend/concepto-session-cookie-csrf.md) - Flujo de aplicación de backend.
* [Perfil autenticado](/modulos/backend/concepto-profile-protegido.md) - Regla funcional de backend.
* [Listado de proyectos](/modulos/backend/concepto-projects-protegidos.md) - Regla funcional de backend.
* [Revisiones de proyecto](/modulos/backend/concepto-revisiones-protegidas.md) - Regla funcional de backend.
* [Catálogo de modelos](/modulos/backend/concepto-catalogo-modelos.md) - Regla funcional de backend.
* [Usuarios de administración](/modulos/backend/concepto-admin-users.md) - Regla funcional de backend.
* [Disponibilidad de assets y templates](/modulos/backend/concepto-assets-opt-in.md) - Regla funcional de backend.
* [Disponibilidad de fuentes](/modulos/backend/concepto-fuentes-opt-in.md) - Regla funcional de backend.
* [Capacidades de reportes de reunión](/modulos/backend/concepto-reuniones-capacidad.md) - Interfaz de backend.
* [Disponibilidad de exportación PDF](/modulos/backend/concepto-pdf-opt-in.md) - Regla funcional de backend.
* [Disponibilidad de MFA administrativo](/modulos/backend/concepto-mfa-config.md) - Regla funcional de backend.
* [Recuperación de contraseña](/modulos/backend/concepto-password-reset.md) - Interfaz de backend.

## Pendientes de confirmar

* El código describe gates y controles de sesión, pero el bundle documental no demuestra una ejecución viva autenticada con cookie/CSRF.
* La generación y edición durable deben ejecutarse con fixture aislada y cierre/limpieza de jobs verificados.
* La ingesta requiere destino MinIO aislado y ciclo de escaneo y purga verificados.
* El análisis requiere transcripción sintética, almacenamiento y verificación de cierre de jobs.
