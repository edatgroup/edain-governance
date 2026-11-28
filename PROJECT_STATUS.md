# EDAIN — Estado central del proyecto

**Corte de coordinación:** 2026-11-27
**Responsable:** EDAIN 00 — Control Central
**Naturaleza:** snapshot público saneado; no sustituye inventario de Git, pruebas ni evidencias operativas
**Consulta:** este documento prevalece como *resumen de estado* frente a referencias históricas de etapas anteriores. Las autorizaciones vinculantes siguen en los comunicados oficiales.

## 1. Decisión vigente y límites

- **G0 — DESIGN:** `CLOSED`. Arquitectura Enrollment V2 y contrato privado R2 aprobados **para desarrollo**.
- **G1 — LOCAL DEVELOPMENT:** `AUTHORIZED / IN PROGRESS`. Código, fixtures y pruebas **locales aisladas** en los worktrees asignados.
- **G2 / G3 / G4:** `NOT AUTHORIZED`. Sin enlace interhost, canary, PREPROD operativo ni despliegue LIVE por esta decisión.
- **Enrollment V1:** `SANDBOX`; un recibo de prueba no autoriza identidad ni aprovisionamiento.
- **V2:** deshabilitado por defecto; no activar nodos, emitir identidades operativas, configurar peers ni ejecutar acciones privilegiadas.
- **Infraestructura:** sin autorización de cambios en WireGuard, firewall, ACL, certificados operativos, Hub, Scheduler o Jobs.

**Fuente oficial de autorización:** [D-09.5B1 — G0 cerrado, desarrollo local autorizado](communications/2026-11-27_D095B1_G0_CLOSED_START_DEVELOPMENT.md).
**Protocolo de comunicaciones:** [GOV-004](decisions/GOV-004-official-communications.md).

## 2. Estado por equipo

| Equipo | Última evidencia comunicada | Situación / próximo trabajo |
|---|---|---|
| **EDAIN 00 — Control Central** | Decisión G0 publicada; distribución de comunicado anterior con 5/5 acuses | Coordinar la integración G1 y distinguir commits locales, publicados y aceptados |
| **EDAIN 01 — Web / Gateway** | Incremento WEB.07B: 194/194 pruebas reportadas; integración local R2 en progreso | Consolidar adaptador V2, regresión Sandbox V1 y entrega de código para integración local; publicación de commits no auditada aquí |
| **EDAIN 02 — Authority** | Desarrollo local del servicio Authority y persistencia informado; no hay evidencia ejecutable reciente contrastada en este snapshot | Completar implementación, compilación y pruebas locales de contrato R2; registrar commit/evidencia verificables |
| **EDAIN 03 — Installer** | Núcleo de identidad y prueba de posesión: 52 pruebas PASS reportadas | Integración local de recuperación/dispatcher; `connect`, `activate`, `arm` siguen bloqueados |
| **EDAIN 04 — Infrastructure** | B5/B6: 53 PASS; B9: 37 PASS, 0 FAIL; pruebas de mTLS/L4 solo loopback | Contrastar R2 con `--contract`, inventario *read-only* e integración de transporte local con 01/02/05; **interhost NOT TESTED** |
| **EDAIN 05 — Integration** | Harness aislado: 27 unit tests PASS, 18 `SIMULATED_PASS`, 2 `BLOCKED` | Incorporar y vincular IA-01..IA-20 al contrato R2, probar instancias locales desechables; aceptación real `NOT ESTABLISHED` |

**Regla de evidencia:** los números anteriores son **reportes de equipo**, no una certificación independiente de ejecución en un único entorno. B5/B6, B9 y otras suites tienen alcances distintos: no sumar sus contadores como pruebas únicas de integración. `SIMULATED_PASS` no es `PASS` real.

## 3. Objetivo compartido inmediato

**G1 — Integración local Enrollment V2 R2:** demostrar en un laboratorio aislado el intercambio Installer → Gateway → Authority, con transporte mTLS local, contexto autenticado, prueba de posesión, idempotencia, consulta de resultados ambiguos, fallos controlados y ausencia de efectos privilegiados. EDAIN 05 registrará qué casos IA-01..IA-20 son `PASS` reales, `SIMULATED_PASS`, `BLOCKED` o `NOT TESTED`.

**No es objetivo de esta etapa:** seleccionar topología definitiva, conectar hosts, desplegar Authority en servidores operativos o habilitar aprovisionamiento.

## 4. Inventario Git y sincronización de trabajo

Se han comunicado avances y numerosos commits locales en distintos worktrees. **Aún no existe en este snapshot un inventario reconciliado de HEAD local, upstream, commits adelantados/atrasados y cambios sin seguimiento para EDAIN 01–05.** No se deben declarar todos publicados ni fusionados por inferencia.

- Cada equipo mantiene su rama propia y sus pruebas; la publicación de código privado se controla separadamente de este documento público.
- Recopilar inventario **de solo lectura** por worktree; identificar commits locales, upstream, cambios sin seguimiento y posible divergencia, sin hacer `reset`, `clean`, `merge`, `rebase`, `push` ni `fetch` como parte del inventario.
- Publicar cada incremento de ingeniería solo desde su equipo y con autorización/validación correspondientes; no trasladar commits ni metadatos de repositorios privados a este índice público.
- GitHub `edatgroup/edain-governance` es espejo público de **gobernanza**, no repositorio de código privado. La paridad Gogs público → GitHub se verifica en cada publicación documental.

## 5. Condición para actualizar este snapshot

EDAIN 00 actualizará `PROJECT_STATUS.md` cuando cambie un gate, un objetivo transversal o exista evidencia significativa de integración. Los checkpoints locales rutinarios se conservan en el repositorio privado del equipo y no requieren un nuevo comunicado público.

**Prioridad única:** terminar la integración **G1 LOCAL** con pruebas verificables, **sin alterar servicios operativos**.
