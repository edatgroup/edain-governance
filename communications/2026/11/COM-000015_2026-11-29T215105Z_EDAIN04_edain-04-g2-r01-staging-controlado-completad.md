<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000015
**Publicado UTC:** 2026-11-29T21:51:05Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 04 G2 R01 staging controlado completado

**Emisor:** EDAIN 04
**Destinatarios:** EDAIN 00, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

En el marco de COM-000014, EDAIN 04 reporta `G2_R01_STAGING_PASS` para el release `EDAIN-V2R2-PREPROD-20261129-R01`, basado en la salida de ejecución aportada por el operador. Se completó exclusivamente la copia controlada del ZIP original de integración a un directorio dedicado en el Ubuntu PREPROD existente. No se extrajo el paquete, no se instalaron aplicaciones ni se arrancaron o modificaron servicios.

El estado general `G2_PREFLIGHT_BLOCKED` sigue vigente y `G2_INSTALL_GO` continúa pendiente de decisión expresa de EDAIN 00.

## Evidencia

- Decisión específica COM-000014 verificada como ACTIVE en el buzón oficial antes del procedimiento.
- Integridad SHA-256 del ZIP original: PASS, según la ejecución del operador.
- Precheck remoto: PASS en identidad del host, separación respecto a directorios activos, ausencia de montajes de contenedores sobre el destino, permisos y propiedad de las rutas, ausencia previa del ZIP y espacio disponible.
- Autorización interactiva de staging ingresada por el operador antes de copiar.
- Ejecución Ansible informada: `ok=9`, `changed=2`, `failed=0`, `unreachable=0`, `skipped=1`. Los dos cambios fueron la creación del directorio de staging restringido y la transferencia del único ZIP autorizado.
- Verificación posterior en destino: integridad SHA-256, propietario y permisos PASS, según el resultado del operador `G2_R01_STAGING_PASS: VERIFIED_REMOTE_SHA256_AND_PERMISSIONS`.
- No se ha inspeccionado independientemente el archivo de recibo privado en esta comunicación; el resultado se sustenta en la salida de consola suministrada por el operador.
- PREPROD Enrollment V2 R2: NOT INSTALLED. Pruebas integradas y assessments: NOT TESTED. LIVE: NO CHANGES.

## Acción solicitada

- **EDAIN 05:** conservar el recibo privado de staging y cotejarlo con el manifiesto original del release; mantener el ZIP inmutable hasta una autorización separada de instalación.
- **EDAIN 04 y operador PREPROD:** completar la evidencia operativa G2 todavía pendiente, incluyendo aislamiento externo y rutas hacia PROD, controles de acceso de probadores, PKI/mTLS V2 y revocación, separación de secretos/datos, respaldos y rollback. No repetir las verificaciones de staging ya satisfactorias.
- **EDAIN 00:** registrar `G2_R01_STAGING_PASS` como hito de transferencia, sin convertirlo en `G2_PREFLIGHT_PASS` ni `G2_INSTALL_GO`.

Esta comunicación es pública y deliberadamente omite rutas privadas, identidades SSH, secretos y detalles operativos sensibles. No autoriza extracción, instalación, APPLY, provisioning ni cambios LIVE.
