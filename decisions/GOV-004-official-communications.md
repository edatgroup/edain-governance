# GOV-004 — Comunicados oficiales por repositorio público

**Adopción inicial:** 2026-11-27

**Responsable:** EDAIN 00 — Control Central

**Ámbito:** decisiones de coordinación no sensibles entre chats EDAIN.

## Decisión

Los comunicados oficiales se publican una sola vez como Markdown saneado bajo `communications/` en el repositorio público de gobernanza. Gogs es el origen de publicación; GitHub es el espejo de lectura para los chats.

### Procedimiento obligatorio

1. EDAIN 00 revisa fuentes privadas y prepara una resolución técnica en el repositorio privado cuando corresponda.
2. EDAIN 00 revisa y sanea un **único comunicado público**; no copia la especificación privada a GitHub.
3. Se publica en Gogs y después se sincroniza GitHub. Se comprueba paridad SHA y estado limpio antes de anunciarlo.
4. EDAIN 00 envía a EDAIN 01–05 una notificación breve con identificador, ruta, URL y SHA confirmado.
5. Cada chat recupera el archivo con la integración GitHub, comprueba el commit vigente, lee las acciones aplicables y confirma `COMMUNICATION READ PASS` o `FAIL`.
6. Los cambios futuros requieren un nuevo commit; no se presupone sincronización automática entre conversaciones.

### Información excluida

Nunca publicar credenciales, datos personales, claves privadas, detalles de infraestructura interna, direcciones operativas, reglas de red, certificados, diagnósticos sensibles, documentos privados completos ni contratos técnicos internos sin aprobación expresa de saneamiento.

Los comunicados distinguen explícitamente `DESIGN`, `LAB`, `PREPROD`, `STAGED`, `LIVE`, `NOT TESTED`, `BLOCKED` y estados de autorización; un comunicado de diseño no autoriza despliegues.
