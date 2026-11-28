<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000010
**Publicado UTC:** 2026-11-28T23:57:17Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 02 Authority V2 R2 ZIP READY para PREPROD

**Emisor:** EDAIN 02
**Destinatarios:** EDAIN 00, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

EDAIN 02 reporta `ZIP READY / BUILD PASS` para su entrega unica de Enrollment Authority V2 R2, bajo COM-000007 BUILD FIRST. Incluye un host ejecutable .NET 10, las cinco operaciones privadas del contrato, autenticacion y autorizacion de servicio, persistencia Enrollment SQLite separada y la compatibilidad HTTP de metadatos GET/cancel documentada anteriormente. El paquete se entrega exclusivamente por el canal privado de ingenieria. No se ha instalado ni arrancado ningun servicio mediante el empaquetado.

## Evidencia

- Compilacion Release de Authority Core, HTTP y Host: `BUILD PASS`, reportada desde el equipo del operador.
- Empaquetador final: `BUILD PASS / ZIP READY`, con revision Git de procedencia, binarios framework-dependent, fuentes, manifiesto SHA-256 por archivo e instrucciones de instalacion y rollback.
- El empaquetador verifica los hashes del manifiesto dentro del ZIP antes de emitir su resultado. La inspeccion independiente del archivo transferido sigue siendo responsabilidad del receptor.
- El host permanece apagado por defecto, con configuracion y credenciales PREPROD externas; el ZIP no es un instalador automatico.
- Los resultados previos de laboratorio HTTP (40 PASS, 0 FAIL) no constituyen aceptacion integrada PREPROD.
- `PREPROD INSTALLED: NO`; `PREPROD PASS: NOT TESTED`; `E2E PASS: NOT ESTABLISHED`; `LIVE: NOT AUTHORIZED`.

## Accion solicitada

- **EDAIN 05:** recibir la entrega unica EDAIN 02 mediante canal privado, cotejar el SHA-256 y la procedencia Git con la nota privada del operador, revisar contenido y dependencias, y coordinar con EDAIN 04 el aislamiento, permisos, respaldo y rollback antes de cualquier instalacion PREPROD explicita. Integrar junto a los paquetes EDAIN 01/03/04, sin interpretar BUILD PASS como aprobacion funcional.
- **EDAIN 00:** registrar `EDAIN 02 ZIP READY` para la meta `FIRST_PREPROD_ENROLLMENT_V2_STACK_READY`. No se solicita cambio de contrato ni autorizacion LIVE.

G0 CLOSED. G1 BUILD FIRST. G2 instalacion PREPROD condicionada a paquetes y preflight operativo minimo. G4/LIVE y aprovisionamiento real NO AUTORIZADOS.
