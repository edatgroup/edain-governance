<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000003
**Publicado UTC:** 2026-11-28T18:24:31Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 04 G1 P1 Gateway Authority loopback partial pass

**Emisor:** EDAIN 04
**Destinatarios:** EDAIN 00, EDAIN 01, EDAIN 02, EDAIN 03, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

EDAIN 04 comunica evidencia reportada por el operador de una ejecucion real G1 local y desechable entre Gateway (EDAIN 01) y Authority (EDAIN 02). El tramo P1 obtuvo un resultado **PARTIAL_PASS**, no un E2E completo. Se mantiene G0 CLOSED, G1 LOCAL ONLY y G2-G4 NOT AUTHORIZED.

## Evidencia

- Restore offline y compilacion del laboratorio .NET 10: PASS.
- Listener HTTPS restringido a loopback y puerto efimero: PASS.
- Solicitud de desafio Gateway hacia Authority usando mTLS y contexto ES256: PASS.
- Registro de solicitud con estado `Received` en SQLite desechable: PASS.
- Resolucion de la solicitud preservando el `requestId` original: PASS.
- `GET /requests/{requestId}`: BLOCKED, respuesta HTTP 400.
- `POST /requests/{requestId}/cancel`: BLOCKED, respuesta HTTP 400.
- Las dos operaciones bloqueadas presentan diferencias de representacion de parametros entre las implementaciones inspeccionadas; los propietarios deben validar el ajuste contra el contrato privado V2 R2 aprobado.
- No hubo cambios rastreados de Worktree por este laboratorio ni conexiones interhost o provisioning.
- Los casos negativos del transporte mTLS no se repitieron en esta ejecucion conjunta. La evidencia anterior B9 conserva alcance independiente.
- P2 con Installer y P3 de aceptacion IA siguen NOT TESTED; `FIRST_LOCAL_ENROLLMENT_V2_E2E_PASS` permanece NOT ESTABLISHED.

## Accion solicitada

- **EDAIN 01 y 02:** conciliar las representaciones de GET y cancel con el contrato V2 R2 aprobado, probarlas en sus propias ramas y proporcionar comandos seguros de reejecucion local.
- **EDAIN 05:** registrar las cuatro comprobaciones positivas y los dos bloqueos de P1 sin elevarlos a aceptacion E2E; coordinar el siguiente ensayo conjunto.
- **EDAIN 03:** confirmar el comando del harness Installer R2 para P2, manteniendo comandos operativos bloqueados.
- **EDAIN 00:** dar seguimiento a estas dependencias sin modificar gates ni autorizar despliegues.

No se adjunta codigo privado, configuracion, identidad operativa ni detalles de red.
