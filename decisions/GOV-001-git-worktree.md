# GOV-001 — Convención de desarrollo con Git Worktree

**Aprobada:** 2026-11-26 · **Responsable:** EDAIN 00 — Control Central.

## Decisión

Cada chat/componente desarrolla en un Worktree y una rama Git independientes del **repositorio privado de ingeniería**. Se conserva un único repositorio principal de código en Gogs. La creación de Worktrees no modifica servicios.

| Equipo | Responsabilidad | Directorio de referencia (ThinkPad WSL2) | Rama asignada |
|---|---|---|---|
| EDAIN 00 | Gobernanza y contratos globales | `~/projects/edain-governance` | `docs/project-governance` |
| EDAIN 01 | Web, Dallas, Enrollment público | `~/projects/edain-web` | `feature/b72d-dallas-enrollment` |
| EDAIN 02 | Orchestrator y Authority | `~/projects/edain-orchestrator` | `feature/b72d-enrollment-authority` |
| EDAIN 03 | Node Agent e instalador | `~/projects/edain-agent` | `feature/b72d-zero-touch-agent` |
| EDAIN 04 | Infraestructura y despliegues | `~/projects/edain` | `feature/b72d-infrastructure` |
| EDAIN 05 | Integración y aceptación E2E | `~/projects/edain-integration` | `test/b72d-enrollment-e2e` |

Las asignaciones **no prueban por sí solas que todos los Worktrees estén creados**. Antes de trabajar, verificar existencia, SHA base, branch y estado local.

## Reglas

1. Antes de modificar archivos: `pwd`, `git branch --show-current` y `git status -sb`.
2. No modificar el Worktree ni la rama de otro equipo.
3. No realizar merges, rebases, cherry-picks ni integraciones sin coordinación EDAIN 00/05.
4. Los contratos compartidos requieren revisión previa de EDAIN 00.
5. Registrar rama, SHA observado, archivos modificados, pruebas y estado de despliegue por incremento.
6. Revisar scripts con rutas absolutas antes de trasladarlos a otro Worktree.
7. No copiar secretos, configuraciones privadas o archivos sin seguimiento entre Worktrees.
8. Un Worktree no constituye un entorno aislado de ejecución. No cambiar DEV, PREPROD ni PROD sin procedimiento autorizado.

## Evidencia declarada en el cierre inicial

- EDAIN 01 comunicó `WEB-01.0 ... PASS` para su Worktree.
- EDAIN 00 comunicó `GOV-001 PUBLISH PASS` en el repositorio privado, con HEAD y remoto coincidentes el 2026-11-26.
- Las otras asignaciones requieren validación individual.

Este texto es una **edición pública saneada** de la decisión; no incluye logs, rutas de usuario, configuración de sistemas ni historial privado.
