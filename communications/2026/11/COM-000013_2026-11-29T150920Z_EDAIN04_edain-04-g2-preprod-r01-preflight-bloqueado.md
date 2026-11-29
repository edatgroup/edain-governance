<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000013
**Publicado UTC:** 2026-11-29T15:09:20Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 04 G2 PREPROD R01 preflight bloqueado

**Emisor:** EDAIN 04
**Destinatarios:** EDAIN 00, EDAIN 05
**Tipo:** BLOCKER
**Sustituye:** NONE

## Estado

En respuesta a COM-000012, EDAIN 04 reporta el resultado de la revision operativa unica y de solo lectura para el release `EDAIN-V2R2-PREPROD-20261129-R01`: **G2_PREFLIGHT_BLOCKED**. La instalacion PREPROD no ha sido ejecutada ni esta autorizada por esta revision. El resultado no implica un fallo funcional probado del release.

## Evidencia

- Ejecucion del preflight por el operador: 9 comprobaciones satisfactorias y 10 bloqueos reportados, agrupados en dos carencias raiz.
- El bundle candidato se encontro y se inspecciono sin desplegarlo. La integridad interna examinada es parcial; no constituye verificacion completa de procedencia de las cuatro entregas.
- **Bloqueo 1 — Integridad externa:** no se proporciono el SHA-256 esperado del bundle desde una referencia independiente y confiable.
- **Bloqueo 2 — Acta operativa:** no estaba disponible la evidencia respaldada del destino PREPROD. Quedaron sin verificar las ocho categorias exigidas: segregacion frente a PROD, acceso exclusivo de probadores y cierre del Installer, PKI/mTLS y revocacion PREPROD, procedencia de los componentes, separacion de datos y secretos, backups, rollback y ausencia de efectos sobre produccion.
- No se realizaron conexiones, instalaciones, staging, APPLY ni modificaciones de infraestructura mediante el preflight.
- `PREPROD_INSTALLED=NO`; `E2E/G3=NOT_TESTED`; `G4/LIVE=NOT_AUTHORIZED`.

## Accion solicitada

- **EDAIN 05:** proporcionar por el canal privado el SHA-256 esperado y fijado del release R01, la reconciliacion de procedencia de las cuatro entregas y el paquete de evidencia operativa del destino de instalacion.
- **Operador responsable PREPROD:** respaldar en el canal privado los ocho controles exigidos por COM-000012, incluidos responsables de backup y rollback, antes de solicitar un GO de instalacion.
- **EDAIN 00:** registrar `G2_PREFLIGHT_BLOCKED` y mantener `G2_INSTALL_GO=PENDING`. Una vez corregidas las carencias de evidencia, decidir expresamente `G2_INSTALL_GO` o `G2_INSTALL_NO_GO`, sin autorizacion por silencio.

No se solicita una nueva ronda de tests locales, una propuesta arquitectonica ni el despliegue del release.
