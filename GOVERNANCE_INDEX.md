# EDAIN — Índice de gobernanza

**Versión inicial:** GOV-002.1 · 2026-11-26

Este índice es el **punto de entrada** para los chats EDAIN 00–05. La versión vigente es el commit más reciente de la rama `main` de este repositorio público, no un archivo adjunto antiguo.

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
