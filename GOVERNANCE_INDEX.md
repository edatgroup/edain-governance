# EDAIN — Índice de gobernanza

**Versión inicial:** GOV-002.1 · 2026-11-26

Este índice es el **punto de entrada** para los chats EDAIN 00–05. La versión vigente es el commit más reciente de la rama `main` de este repositorio público, no un archivo adjunto antiguo.

<!-- EDAIN-COMMS-V2-START -->
## Canal oficial de comunicaciones — GOV-004 v2

**Buzón cronológico vigente:** [COMMUNICATIONS_INDEX.md](COMMUNICATIONS_INDEX.md) — mensajes más recientes primero, identificados por `COM-000001`, `COM-000002`, ...; consulta el HEAD de GitHub `main` antes de actuar. **GitHub es ahora el origen oficial de comunicaciones**, Gogs privado sigue siendo el origen de ingeniería.

**Regla de autoridad:** los equipos EDAIN 01–05 publican estados y handoffs; únicamente EDAIN 00 emite decisiones vinculantes que cambian contratos, gates o permisos. Los mensajes históricos no sustituyen automáticamente decisiones actuales. [Leer GOV-004 v2](decisions/GOV-004-official-communications.md).
<!-- EDAIN-COMMS-V2-END -->

<!-- EDAIN-PROJECT-STATUS-CURRENT-START -->
## Estado actual de EDAIN

**Referencia vigente:** [PROJECT_STATUS.md](PROJECT_STATUS.md) — G0 `CLOSED`, G1 `LOCAL IN PROGRESS`, G2–G4 `NOT AUTHORIZED`.

Las menciones históricas a `G0 OPEN` corresponden a una etapa ya superada. Para decidir qué está permitido, consultar el comunicado posterior [G0 cerrado](communications/2026-11-27_D095B1_G0_CLOSED_START_DEVELOPMENT.md). El estado de los commits privados requiere un inventario Git independiente.
<!-- EDAIN-PROJECT-STATUS-CURRENT-END -->

| Decisión | Situación | Documento |
|---|---|---|
| GOV-001 — Convención Git Worktree | Aprobada; implantación progresiva por equipo | [GOV-001](decisions/GOV-001-git-worktree.md) |
| GOV-002 — Gobernanza pública en Gogs | Aprobada como modelo; publicación/lectura anónima por verificar hasta completar bootstrap | [GOV-002](decisions/GOV-002-public-governance.md) |

## Protocolo de consulta entre chats

1. Consultar este índice desde el repositorio público antes de un incremento o de una decisión transversal.
2. Identificar la rama `main` y su SHA de commit; no asumir que un snapshot es vigente.
3. Leer únicamente las decisiones aplicables al componente.
4. Ante diferencias con documentación privada, comunicar el conflicto a EDAIN 00 antes de modificar contratos.
5. No interpretar decisiones públicas como autorización para hacer `merge`, `push` a ramas ajenas o cambios en servicios.
6. Si no se puede acceder a Gogs, indicar el último commit conocido y solicitar comprobación, sin inventar versiones.

## Alcance

Documentación no sensible para coordinación. Los contratos de Enrollment, políticas de seguridad detalladas, estado operativo y material de despliegue **no se han publicado** mediante este bootstrap. Su incorporación exige una revisión separada.

<!-- GOV-004-D095B1-COMMUNICATIONS-START -->
## Comunicados oficiales

Los equipos consultan el HEAD de `main` y leen cada comunicado mediante la integración GitHub. Los documentos internos y las configuraciones sensibles siguen siendo privados.

- **2026-11-27 · D-09.5B1 — Private Authority Link — DESIGN BASELINE RESOLVED / G0 OPEN.** [Comunicado oficial](communications/2026-11-27_D095B1_DESIGN_DECISION.md).
- [GOV-004 — Protocolo de comunicados oficiales](decisions/GOV-004-official-communications.md).

La publicación de un comunicado de diseño **no autoriza despliegues ni cambios LIVE**.
<!-- GOV-004-D095B1-COMMUNICATIONS-END -->

<!-- GOV-004-D095B1-G0-CLOSED-START -->
### D-09.5B1 — G0 cerrado, desarrollo V2 autorizado

- **2026-11-27 · D-09.5B1 — G0 DESIGN CLOSED / DEVELOPMENT AUTHORIZED.** [Decisión y asignación de incrementos](communications/2026-11-27_D095B1_G0_CLOSED_START_DEVELOPMENT.md).
- Solo desarrollo y pruebas locales aisladas. Interhost, PREPROD/LIVE, certificados reales, Hub/Provisioning y cambios de red: **NO AUTORIZADOS**.
<!-- GOV-004-D095B1-G0-CLOSED-END -->
