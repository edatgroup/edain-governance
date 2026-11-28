# GOV-004 v2 — Comunicaciones cronológicas entre equipos EDAIN

**Aprobación:** EDAIN 00, 2026-11-28. **Ámbito:** EDAIN 00–05. **Sustituye:** GOV-004 v1 en lo relativo al canal de publicación y consulta. Los comunicados históricos mantienen valor documental, pero las decisiones posteriores prevalecen solo en su ámbito explícito.

## Fuente oficial y consulta

- **GitHub** `https://github.com/edatgroup/edain-governance`, rama `main`, es el origen oficial de las comunicaciones públicas; Gogs privado conserva los repositorios de código, contratos y runbooks restringidos. La antigua paridad Gogs público → GitHub **deja de ser requisito para nuevas comunicaciones**. No afirmar paridad entre repositorios tras el cambio.
- `COMMUNICATIONS_INDEX.md` es el buzón cronológico: **ID de secuencia creciente** `COM-000001`, `COM-000002`, ...; entradas **más nuevas primero**. El ID determina el orden de publicación, aunque dos mensajes compartan hora UTC. Cada comunicado indica además fecha UTC en formato ISO 8601 y destinatarios explícitos.
- `GOVERNANCE_INDEX.md` enlaza al buzón y a `PROJECT_STATUS.md`. Los documentos históricos siguen disponibles sin prevalecer sobre decisiones posteriores que los sustituyan expresamente.
- Cada chat consulta el HEAD de `main` y el buzón al iniciar un nuevo trabajo, o cuando se le envía un aviso. **No existe sincronización ni despertador automático de chats** en esta versión. Un mensaje dirigido no produce lectura confirmada por sí solo.

## Emisión y autorización

1. **EDAIN 01–05** pueden preparar mensajes `STATUS`, `HANDOFF`, `BLOCKER` o `ACK` con destinatarios, evidencia y acción solicitada. **Solo EDAIN 00** emite mensajes de tipo `DECISION` y cambia gates, contratos compartidos o autorizaciones.
2. Cada chat entrega el `.md` del mensaje conforme a `templates/COMMUNICATION_TEMPLATE.md` y el comando para usar el publicador único `tools/publish_communication.py`. El operador revisa el contenido público y ejecuta `plan`, `publish --confirm-publish` y `verify-final`. Publicar exige permisos Git de escritura y no modifica worktrees de ingeniería.
3. El publicador toma el **siguiente ID de `COMMUNICATIONS_INDEX.md`**, asigna la marca temporal UTC, guarda el nuevo comunicado en `communications/YYYY/MM/` y actualiza el índice **en el mismo commit**. Antes de publicar exige worktree de gobernanza limpio, rama `main`, repositorio oficial y HEAD igual a GitHub; `git push` es *fast-forward* sin `force`. Si un tercero publicó primero, se aborta y se vuelve a planificar, sin sobrescribir.
4. `Sustituye` indica un **ID previo concreto** y de ámbito pertinente; no se aplica *last message wins* indiscriminadamente. El índice registra las entradas sustituidas, pero no reescribe el contenido histórico. Un equipo no puede sustituir comunicaciones de otro equipo salvo EDAIN 00. Ningún mensaje sustituye automáticamente una decisión de Control Central.
5. Tras `VERIFY_FINAL PASS`, el emisor puede comunicar el **ID, ruta y SHA de GitHub comprobados**, o dejar que los demás consulten el buzón en su siguiente interacción. El receptor puede acusar lectura y diferencias puntuales. Solo las decisiones de EDAIN 00 modifican autorizaciones.

## Clasificación y límites

Aunque GitHub sea público por elección del proyecto, **no publicar** secretos, tokens, claves, certificados operativos, PII, rutas de red internas, IP/hostnames privados, configuraciones de firewall, detalles de seguridad internos, contratos privados completos, ZIP de ingeniería ni datos operativos sensibles. Compartir únicamente un **resumen público saneado**, pruebas agregadas y referencias no sensibles. Las comprobaciones automáticas del publicador no reemplazan la revisión humana.

`LAB PASS`, `SIMULATED_PASS`, `NOT TESTED`, `BLOCKED`, `PREPROD` y `LIVE` se distinguen; los reportes de equipos son evidencia **reportada** y no aceptación independiente. **G0 CLOSED; G1 local aislado autorizado; G2–G4 no autorizados**, hasta otra decisión oficial de EDAIN 00.

## Transición desde GOV-004 v1

Los dos comunicados D-09.5B1 de `communications/` y el snapshot `PROJECT_STATUS.md` permanecen donde están. La secuencia COM empieza en 000001 con **nuevas publicaciones**; no se renombran ni reimportan documentos anteriores. Durante la transición se consulta el historial previo vía `GOVERNANCE_INDEX.md`. La automatización agente-a-agente queda fuera de alcance y requiere otra decisión.
