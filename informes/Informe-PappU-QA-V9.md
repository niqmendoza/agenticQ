# Piloto PappU con QA V9

**24 de noviembre de 2026**, de 22:31:49 a 22:32:54 en Argentina.

**Dictamen inconcluso.** V9 ejecutó una sola suite contra PappU en Docker local. De 33 intentos, 17 de API y 11 de interfaz aprobaron. Cinco casos de interfaz quedaron bloqueados antes de llegar a su pantalla por el límite de inicios de sesión verificado en los logs de la API. Entre los 59 recorridos del inventario, 27 aprobaron, 5 quedaron inconclusos por el bloqueo y 27 siguieron pendientes.

La ejecución registró **64 criterios aprobados y 7 bloqueados**. Los resultados de los casos completados dieron cero aserciones fallidas.

## Entorno y alcance

- Aplicación Angular y API del Compose local, con Chrome real y acceso por cookie. El preflight verificó conectividad, navegador y presencia de credenciales de QA.
- Las dos imágenes desplegadas quedaron identificadas por digest en el dictamen. d6e4b02 identifica el checkout del segundo cerebro en el Escritorio y 147732b el checkout local de Compose. Las imágenes carecen de etiqueta OCI que permita vincularlas con esos commits.
- El OpenAPI observado declara **65 rutas y 71 operaciones**. La suite ejecutó 14 rutas GET distintas, 13 declaradas en el contrato más el documento OpenAPI. Los casos sobre la misma ruta pueden comprobar campos diferentes. Los 59 recorridos forman el denominador funcional de esta campaña.
- Se usó una organización de QA aislada, con dos cuentas sintéticas y una presentación de seis diapositivas creada por la API autenticada a partir de un fixture V9. La limpieza oficial confirmó la ausencia posterior de la organización y retiró el archivo efímero de credenciales.

## Las tres etapas

| Etapa | Entrega verificada |
|---|---|
| 01 · Análisis | 24 notas canónicas y 196 fragmentos indexados. 15 consultas y 25 ampliaciones dirigidas sobre el índice. 59 recorridos documentados con citas validadas. [Log 01](../v9/01-analisis/logs/log01.md) |
| 02 · Diseño | 33 casos, 140 filas en el CSV de 13 columnas, contrato del despliegue, fixture sintético y 27 pendientes con motivo y siguiente acción. [Log 02](../v9/02-casos/logs/log02.md) |
| 03 · Ejecución | Preflight sin bloqueos. 33 intentos contra la instancia local, con dictamen, evidencias, HTML, JUnit y ZIP. [Log 03](../v9/03-ejecuciones/logs/log03.md) |

## Cobertura del encargo

| Familia | Recorridos | Aprobados | Inconclusos | Pendientes |
|---|---:|---:|---:|---:|
| Identidad y acceso | 10 | 6 | 0 | 4 |
| Administración | 7 | 2 | 1 | 4 |
| Proyectos y editor | 6 | 4 | 0 | 2 |
| Asistente e IA | 5 | 2 | 0 | 3 |
| Plantillas | 5 | 1 | 1 | 3 |
| Fuentes y datos | 5 | 1 | 1 | 3 |
| Reuniones | 5 | 1 | 1 | 3 |
| Recursos y adjuntos | 4 | 2 | 0 | 2 |
| Presentación y exportación | 4 | 3 | 0 | 1 |
| Salud y configuración | 3 | 3 | 0 | 0 |
| Apariencia y marca | 3 | 1 | 1 | 1 |
| Contrato y Swagger | 2 | 1 | 0 | 1 |

**API** cubrió salud, configuración, contrato, sesión anónima, respuestas 401 esperadas y capacidades públicas. Los ciclos autenticados y funcionales que exceden estas comprobaciones tienen requisitos separados.

**Interfaz** cubrió ingreso y cierre de sesión, apertura del formulario de recuperación, edición del perfil sintético, búsqueda de una presentación, pantalla de ideación, cambio de tema, edición y guardado en el servidor, avance de diapositiva, descarga HTML y apertura del panel de recursos. La descarga dejó extensión .html, 157,165 bytes y SHA-256 en el evento.

## Cinco casos bloqueados por el login

Cada caso Playwright abrió su propio contexto y parte de ellos inició sesión con el mismo actor. El preflight comprobó las dependencias. La serie de logins alcanzó el límite durante la suite. Tras enviar el formulario, el runner esperó el dashboard. El registro del servicio mostró **HTTP 429** en la operación normal de login dentro de la ventana de cada uno de los cinco casos. La suite ejecutó un intento por caso con la configuración original.

| Caso | Pantalla que quedó pendiente | Evidencia |
|---|---|---|
| UI-SOURCES | Biblioteca de fuentes | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-SOURCES-a1fd940827d1438ba5b8c8dfe0738c04.md) |
| UI-TEMPLATES | Catálogo de plantillas | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-TEMPLATES-ec2e2002fb494a3f8b69fad933498e33.md) |
| UI-MEETINGS | Formulario de reportes | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-MEETINGS-e6e10fe18ff84ca2833ae074b9cc073b.md) |
| UI-ADMIN-USERS | Administración de usuarios | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-ADMIN-USERS-ae02716964564af382c11a4441b77191.md) |
| UI-BRANDING | Identidad de marca | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-BRANDING-86a2e09d015740c880f80a95cdb3a50c.md) |

La [correlación sanitizada](../v9/03-ejecuciones/logs/pappu-piloto-v9-ejecucion/255ec549e86340d8b17a3d9a6f54208b/login-correlacion.json) registra únicamente caso, hora y estado del servidor.

## Tiempo y consumo

- Tiempo acumulado de los 33 intentos · **64,931 s**. API · 2,814 s en total.
- Los cinco bloqueos de UI acumularon **48,963 s** (aproximadamente 75 % del tiempo de intentos). Cada bloqueo esperó el control de dashboard.
- Mediana de los 11 intentos UI aprobados · 1,188 s. Tiempo del comando de etapa 03 · 65,756 s, incluidos los artefactos.
- El consumo nativo de tokens de la conversación quedó sin medición. Los recorridos de IA con inferencia se conservaron como pendientes.

## Qué conviene corregir antes de repetir

1. Preparar una sesión de navegador por actor para los recorridos generales, con una preparación limpia entre casos. Usar contextos nuevos en las pruebas de login y logout. Esto respeta el límite del producto y reduce los inicios repetidos.
2. Registrar el estado HTTP de autenticación antes de esperar el dashboard. Un 429 debe quedar como bloqueo específico de login.
3. Agregar soporte declarado de sesión por cookie y CSRF a V9 para API autenticada de PappU. Para las cargas, declarar el origen de almacenamiento local y verificar el cierre de la fixture.
4. Correr ciclos pendientes con controles habilitados y proveedor aislado donde corresponda. PDF y MFA administrativo figuran deshabilitados en el despliegue. Swagger interactivo depende del CDN. La suite observó por separado el contrato público.

## Artefactos

- [Dictamen JSON](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/dictamen.json) · [Reporte HTML](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/reporte%20gerencial.html) · [JUnit](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/junit.xml) · [ZIP de resultados](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados.zip)
- [CSV de casos](../v9/02-casos/salidas/pappu-piloto-v9-casos/casos-qa.csv) · [Pendientes por requisito](../v9/02-casos/salidas/pappu-piloto-v9-casos/pendientes-detalle.json) · [Encargo de 59 recorridos](../v9/01-analisis/salidas/pappu-piloto-v9-analisis/encargo.json)
- [OpenAPI capturado](../v9/02-casos/entradas/pappu-piloto-v9/openapi-desplegado.json) · [Preflight](../v9/03-ejecuciones/logs/pappu-piloto-v9-preflight/93c15e12c0fd4f3da04fa7a3a423cf3a/preflight.json) · [Limpieza de la fixture](../v9/03-ejecuciones/logs/pappu-piloto-v9-ejecucion/255ec549e86340d8b17a3d9a6f54208b/limpieza-fixture.json)
- [Piloto histórico de PappU](../v4/docs/PILOTO-PAPPU.md)

En el contrato de la suite, la ruta pública del documento OpenAPI se agregó como anexo de QA porque el esquema desplegado no se enumera a sí mismo. El archivo capturado se conservó por separado.

## Resultado por caso

| Caso | Superficie | Estado | Duración (s) | Evidencia |
|---|---|---|---:|---|
| API-LIVE · La API de PappU informa que está activa | API | Aprobado | 0,191 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-LIVE-a6f8194ce1224d62829f26cbf6bc441f.md) |
| API-READY · La API informa readiness de las dependencias configuradas | API | Aprobado | 0,200 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-READY-eb3b351f70374052b4dfa2858419918c.md) |
| API-CONFIG · La configuración pública habilita autenticación y persistencia | API | Aprobado | 0,158 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-CONFIG-d4a4cc209ec84ad6b629374b88658f9f.md) |
| API-OPENAPI · PappU sirve su descripción OpenAPI | API | Aprobado | 0,169 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-OPENAPI-b61f9f6f23264007bd4a6f78e26ff534.md) |
| API-SESSION · La sesión consultada sin cookie se identifica como anónima | API | Aprobado | 0,161 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-SESSION-c8a79f36e6194316a34109ff170bd134.md) |
| API-PROFILE · El perfil exige una sesión | API | Aprobado | 0,157 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-PROFILE-b22072c8e05c4879886ba0e0ecc8d393.md) |
| API-PROJECTS · La lista de proyectos exige una sesión | API | Aprobado | 0,177 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-PROJECTS-61faf2a9e24945018de21e1b353f4952.md) |
| API-REVISIONS · Las revisiones del proyecto sintético exigen una sesión | API | Aprobado | 0,164 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-REVISIONS-fb0db9cb0b594772ad1746c1f965af82.md) |
| API-MODELS · La lista de modelos exige una sesión | API | Aprobado | 0,157 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-MODELS-352d4355cff14c4593b00c09f49f4bbf.md) |
| API-ADMIN · La lista de usuarios exige una sesión | API | Aprobado | 0,160 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-ADMIN-2b0ee4bb12ad4d428c5cb83efe782bd0.md) |
| API-ASSETS · PappU publica capacidades de recursos | API | Aprobado | 0,160 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-ASSETS-0c1d7e22a06f4e51b2a72480c09e74ab.md) |
| API-TEMPLATES · PappU anuncia plantillas HTML | API | Aprobado | 0,157 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-TEMPLATES-8d5ed88f10744a9d8d30df4e9b8265a5.md) |
| API-SOURCES · PappU publica capacidades de fuentes | API | Aprobado | 0,160 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-SOURCES-594c0f55641442418b464dcc461f0aba.md) |
| API-MEETINGS · PappU publica capacidades de reportes | API | Aprobado | 0,161 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-MEETINGS-2440df2ee72942c286e32d9f46cceda9.md) |
| API-PDF · El entorno informa deshabilitada la exportación PDF | API | Aprobado | 0,157 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-PDF-885d749ae3c04092b7cd7052ce4ee722.md) |
| API-MFA · El entorno informa deshabilitada la autenticación multifactor administrativa | API | Aprobado | 0,165 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-MFA-33008aca8bb1445d953427cd3d982b24.md) |
| API-RECOVERY · El entorno anuncia recuperación de contraseña | API | Aprobado | 0,160 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/API-RECOVERY-621691cdb85f4fb89f1732d2fe496ba8.md) |
| UI-LOGIN · Ingreso real del administrador de QA | UI | Aprobado | 1,188 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-LOGIN-936042d3ff374501a8666c597864bd3d.md) |
| UI-LOGOUT · Cerrar sesión desde el perfil de QA | UI | Aprobado | 1,217 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-LOGOUT-dd62c3a08a5e4472937fae9e085e22d9.md) |
| UI-RECOVERY · Navegar a la pantalla de recuperación desde el login | UI | Aprobado | 0,752 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-RECOVERY-431b20a1f4134a81bba5e0c73c0be675.md) |
| UI-PROFILE · Guardar un cambio en el perfil sintético | UI | Aprobado | 1,093 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-PROFILE-0e0f6204800440268c93bb065b87ffb6.md) |
| UI-WORKSPACE · Encontrar una presentación propia desde el dashboard | UI | Aprobado | 0,991 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-WORKSPACE-5a57a99a91fa472e8f17b873e0323615.md) |
| UI-IDEATION · Abrir el formulario de ideación sin iniciar generación | UI | Aprobado | 1,065 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-IDEATION-6dcf9c57652841bb9f30c7a0fb3b5bb7.md) |
| UI-THEME · Cambiar al modo oscuro desde la interfaz | UI | Aprobado | 1,072 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-THEME-0d7dcff6635d47acb72c01ccc6084f4b.md) |
| UI-EDITOR · Editar y guardar el título del proyecto aislado | UI | Aprobado | 2,090 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-EDITOR-d99b5030cca243ed964d7c21c10da600.md) |
| UI-PRESENTER · Avanzar una diapositiva en el modo presentación | UI | Aprobado | 1,257 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-PRESENTER-4598671bb0cd4e7283c23ccfe5a0ada4.md) |
| UI-EXPORT · Descargar el HTML de la presentación sintética | UI | Aprobado | 1,197 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-EXPORT-1482873ee6dd43c0a2d566788dbf8079.md) |
| UI-ASSETS · Abrir la biblioteca de recursos del editor | UI | Aprobado | 1,232 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-ASSETS-eb21c3fa334b467fa986ee84e2dafd3b.md) |
| UI-SOURCES · Abrir la biblioteca privada de fuentes del proyecto | UI | Bloqueado | 9,839 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-SOURCES-a1fd940827d1438ba5b8c8dfe0738c04.md) |
| UI-TEMPLATES · Consultar la pestaña de plantillas de PappU | UI | Bloqueado | 9,794 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-TEMPLATES-ec2e2002fb494a3f8b69fad933498e33.md) |
| UI-MEETINGS · Abrir el formulario de nuevo reporte de reuniones | UI | Bloqueado | 9,750 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-MEETINGS-e6e10fe18ff84ca2833ae074b9cc073b.md) |
| UI-ADMIN-USERS · Consultar los usuarios de la organización sintética | UI | Bloqueado | 9,810 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-ADMIN-USERS-ae02716964564af382c11a4441b77191.md) |
| UI-BRANDING · Consultar la pestaña Identidad de marca | UI | Bloqueado | 9,770 | [Intento](../v9/03-ejecuciones/salidas/pappu-piloto-v9-ejecucion/resultados/evidencias/UI-BRANDING-86a2e09d015740c880f80a95cdb3a50c.md) |

## Recorridos sin caso

| Recorrido | Motivo |
|---|---|
| API-ADMIN-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-AI | La generación y edición disparan trabajos físicos y un ciclo de confirmación, aplicación y descarte. |
| API-ASSETS-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-MEETING-ANALYSIS | El análisis requiere transcripción propia, almacenamiento de cuarentena y confirmación de que el proveedor no deja jobs activos. |
| API-MEETINGS-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-MFA-FLUJO | El despliegue declara admin_mfa=false. |
| API-MODELS-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-PDF-FLUJO | El despliegue declara pdf_export=false. |
| API-PROFILE-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-PROJECTS-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-RECOVERY-FLUJO | El ciclo completo envía mensajes al Mailpit y exige limpiar los mensajes de las cuentas sintéticas. |
| API-REVISIONS-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-SESSION-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-SOURCE-EXTRACT | La validación de ingesta exige destino MinIO de origen diferente y ciclo de escaneo/purga. El perfil de navegador V9 permite mutaciones solo en el origen de PappU. |
| API-SOURCES-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| API-TEMPLATES-FLUJO | La operación autenticada requiere cookie de sesión y, para escrituras, CSRF; el canal API V9 solo admite Bearer. |
| UI-ADMIN-MFA | El despliegue declara admin_mfa=false. |
| UI-ADMIN-USERS-FLUJO | Se cubrió lectura de miembros de la organización aislada. Altas y suspensiones quedan como recorridos separados. |
| UI-ASSETS-FLUJO | La carga real usa un origen MinIO diferente y necesita limpieza de objetos. |
| UI-BRANDING-FLUJO | Edición de marca requiere modo demo y limpieza del almacenamiento del navegador. |
| UI-IDEATION-FLUJO | La inferencia real exige aislamiento de trabajos y comprobación de cierre. |
| UI-MEETINGS-FLUJO | El reporte completo requiere VTT/DOCX fixture, carga al storage, análisis y cierre de jobs. |
| UI-RECOVERY-FLUJO | Se validó el formulario sin iniciar envíos ni regenerar credenciales. |
| UI-SOURCES-FLUJO | La carga, promoción y descarga requieren acceso al destino MinIO dedicado y cleanup verificado. |
| UI-SWAGGER | Swagger usa JavaScript y CSS en un CDN externo al circuito local; el contrato OpenAPI se observó por API. |
| UI-TEMPLATES-FLUJO | La importación HTML persiste archivos en MinIO y exige limpieza de versiones. |
| UI-VISUAL-DIRECTIONS | La edición administrativa de direcciones visuales es exclusiva del modo demo; el Compose corre con autenticación. |
