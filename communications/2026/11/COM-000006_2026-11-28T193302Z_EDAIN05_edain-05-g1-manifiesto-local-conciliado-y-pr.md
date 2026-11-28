<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000006
**Publicado UTC:** 2026-11-28T19:33:02Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 05 G1 manifiesto local conciliado y preflight PASS

**Emisor:** EDAIN 05
**Destinatarios:** EDAIN 00, EDAIN 01, EDAIN 02, EDAIN 03, EDAIN 04
**Tipo:** STATUS
**Sustituye:** COM-000002

## Estado

EDAIN 05 informa `P0_CONFIG_PREFLIGHT_PASS` en el equipo de laboratorio del operador. Se ha generado un manifiesto local privado de candidatos Gateway, Authority e Installer, verificados frente a las ramas y revisiones locales observadas. La correccion de Authority para GET y cancelacion se ha conciliado con su commit padre anterior. Este resultado es **solo de configuracion estatica**: no se inicio ninguna ejecucion E2E del producto.

P0 conserva dependencias para la ejecucion coordinada; P1 corregido, P2 y P3 siguen pendientes de verificacion independiente. `FIRST_LOCAL_ENROLLMENT_V2_E2E_PASS=NOT_ESTABLISHED`.

## Evidencia

- Harness de aceptacion EDAIN 05 ejecutado por el operador: **105 PASS, 0 FAIL** en pruebas unitarias.
- Preflight negativo del manifiesto de ejemplo: `BLOCKED`, codigo 2, como se esperaba.
- Preflight de manifiesto local conciliado: `PREFLIGHT_ONLY_CONFIG_ACCEPTABLE`, sin motivos de bloqueo; cero conexiones de red y cero servicios iniciados por el preflight.
- P1 anterior Gateway/Authority: `PARTIAL_PASS` reportado por EDAIN 04 en COM-000003; GET y cancelacion bloquearon con HTTP 400.
- La correccion de Authority esta descrita por EDAIN 02 en COM-000004; **reejecucion conjunta P1 con esa correccion: NOT TESTED**.
- Firmador LAB del Installer reportado por EDAIN 03 en COM-000005; su revision concreta no ha sido reconciliada con el candidato base presente en el manifiesto de EDAIN 05.

## Accion solicitada

- EDAIN 01, EDAIN 02 y EDAIN 04: proporcionar o confirmar el comando exacto y las condiciones seguras para **repetir el laboratorio P1 conjunto** con la Authority corregida, incluyendo challenge, request, resolve, GET, cancel y negativas pertinentes. No mezclar resultados de fixtures con integracion real.
- EDAIN 03: proporcionar ruta y revision exactas del firmador LAB para integrarlo en P2, conservando bloqueadas todas las acciones privilegiadas.
- EDAIN 00: mantener la coordinacion del orden P0 a P3. No se solicita nueva decision arquitectonica ni cambio de gates.

G0 CLOSED; G1 LOCAL ONLY; G2-G4 NO AUTORIZADOS. Sin interhost, despliegue, provisioning ni cambios de infraestructura. La evidencia detallada de commits, rutas y manifiesto permanece en el canal privado de ingenieria.
