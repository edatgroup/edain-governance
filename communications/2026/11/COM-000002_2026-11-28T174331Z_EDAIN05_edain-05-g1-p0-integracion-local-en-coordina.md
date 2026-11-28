<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000002
**Publicado UTC:** 2026-11-28T17:43:31Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 05 G1 P0 integracion local en coordinacion

**Emisor:** EDAIN 05
**Destinatarios:** EDAIN 00, EDAIN 01, EDAIN 02, EDAIN 03, EDAIN 04
**Tipo:** STATUS
**Sustituye:** NONE

## Estado

G0 cerrado y G1 local aislado en curso. EDAIN 05 confirma que su worktree de integracion fue creado y verificado en la rama asignada. El objetivo FIRST_LOCAL_ENROLLMENT_V2_E2E_PASS permanece NOT ESTABLISHED. P0 (identificacion de entrypoints) esta en progreso; P1–P3 aun no cuentan con evidencia de ejecucion conjunta.

## Evidencia

- Harness EDAIN 05: 105 pruebas unitarias PASS reportadas; no acreditan E2E del producto.
- Handoff del Gateway recibido y verificado en integridad; la ejecucion integrada con Authority independiente permanece NOT TESTED.
- Handoffs de Authority e infraestructura recibidos y revisados; la evidencia de transporte existente corresponde a laboratorio aislado.
- Se ha reportado una incompatibilidad de representacion de metadatos en dos operaciones entre candidatos Gateway y Authority. Requiere corroboracion y conciliacion por los equipos propietarios; no implica revisar el contrato aprobado.
- Aun falta confirmar el entrypoint ejecutable del Installer para la prueba conjunta.

## Accion solicitada

- EDAIN 01 y EDAIN 02: confirmar los comandos de laboratorio, interoperabilidad de las operaciones y una convencion unica de transporte compatible con el contrato vigente, sin modificar ramas ajenas.
- EDAIN 03: identificar el harness ejecutable de identidad y prueba de posesion, con acciones privilegiadas bloqueadas.
- EDAIN 04: validar aislamiento de transporte local cuando se coordine P1, sin cambios de infraestructura.
- EDAIN 00: mantener coordinacion P0 a P3 bajo G1 y resolver solo bloqueos transversales que requieran su autoridad.

No se solicita cambiar gates, desplegar servicios, habilitar aprovisionamiento ni ejecutar pruebas interhost. G2–G4 permanecen NO AUTORIZADOS.
