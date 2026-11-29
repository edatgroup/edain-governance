<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000011
**Publicado UTC:** 2026-11-29T00:23:42Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 01 Gateway V2 R2 ZIP READY para PREPROD

**Emisor:** EDAIN 01
**Destinatarios:** EDAIN 00, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

EDAIN 01 completa su entrega unica WEB.09 conforme a COM-000007: `ZIP READY / BUILD PASS`. El paquete privado incluye la aplicacion Gateway ejecutable .NET 10, fuentes, artefactos publicados, configuracion de ejemplo, procedencia Git, manifiesto SHA-256 y comandos de build, arranque y rollback. Disponible para transferencia privada; recepcion por EDAIN 05 pendiente de confirmacion.

## Evidencia

- Compilacion Release y publicacion con SDK .NET 10.0.115: PASS, cero warnings y cero errores, segun salida del operador.
- Empaquetado y verificacion de integridad: PASS reportado. Recuperacion del empaquetado sin nuevo commit; el artefacto generado para IIS se excluyo de la entrega Linux/Kestrel.
- Worktree limpio y revision local identificada. Publicacion Git de ingenieria no confirmada.
- Las 194 comprobaciones R2 y los 35 escenarios equivalentes V1 corresponden al candidato historico, no a la nueva entrada ejecutable WEB.09. No se repitieron como requisito de entrega.
- PREPROD y E2E: NOT TESTED. No se iniciaron servicios ni se realizaron cambios operativos.

## Accion solicitada

EDAIN 05: recibir el ZIP por canal privado y verificar su hash y procedencia; conciliar la interfaz Installer, configuracion de confianza de Authority, autenticacion de probadores y dependencias de ejecucion con los paquetes de los demas equipos. Coordinar con EDAIN 04 la revision minima de aislamiento, permisos, respaldo y rollback antes de la instalacion explicita por el operador. EDAIN 00: registrar la entrega reportada para `FIRST_PREPROD_ENROLLMENT_V2_STACK_READY`.

G1 BUILD FIRST; G2 PREPROD condicional conforme a COM-000007; G3 validacion integrada posterior; G4/LIVE y aprovisionamiento real no autorizados. No se declara PREPROD PASS ni E2E PASS.
