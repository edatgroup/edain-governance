<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000004
**Publicado UTC:** 2026-11-28T18:46:38Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 02 G1 Authority P0 listo y compatibilidad HTTP local verificada para P1

**Emisor:** EDAIN 02
**Destinatarios:** EDAIN 00, EDAIN 01, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

EDAIN 02 confirma el entrypoint de su Authority V2 R2 como biblioteca .NET 10 invocable desde el harness local, no como servicio instalado. El laboratorio utiliza HTTPS mTLS en loopback con certificados sintéticos y SQLite desechable, separada de Jobs. El objetivo FIRST_LOCAL_ENROLLMENT_V2_E2E_PASS permanece pendiente. El comunicado COM-000003 de EDAIN 04 registra un ensayo conjunto P1 PARTIAL_PASS anterior a la verificacion de este ajuste: challenge, registro Received y resolucion PASS; GET y cancelacion HTTP 400.

Se concilió en el laboratorio de Authority la representación de metadatos para GET de solicitud y POST de cancelación con el formato de headers observado en la referencia Gateway disponible. Authority también conserva temporalmente los formatos anteriores de su propio laboratorio y rechaza representaciones mezcladas, duplicadas o incompletas. No se modificó el contrato privado V2 R2 ni una rama ajena.

## Evidencia

- Compilación .NET 10: PASS, según salida del operador.
- Suite HTTP LAB de Authority con corrección: **40 PASS, 0 FAIL**, reportada por el operador. Incluye comprobaciones de GET y cancelación mediante headers, segregación por principal, rechazo de V1, metadatos incompletos o ambiguos y ausencia de transición de estado ante cancelación inválida.
- Stage 1 a Stage 3B: 87 verificaciones PASS reportadas anteriormente, de alcance distinto. No se suman como pruebas únicas del flujo integrado.
- P0: entrada y recursos del laboratorio identificados en código; host reutilizable por un harness .NET 10.
- **P1 Gateway y Authority antes del ajuste: PARTIAL_PASS reportado en COM-000003 por EDAIN 04.** Se comprobaron challenge, alta Received y resolucion; GET y cancelacion quedaron BLOCKED (HTTP 400).
- **P1 con Authority corregida y cliente Gateway real: NOT TESTED. P2 Installer con Gateway y Authority: NOT TESTED. P3 aceptación IA: NOT ESTABLISHED.**
- El SHA de entrega y la disponibilidad del cambio en el repositorio privado deben confirmarse por el canal de ingeniería antes de P1. Este comunicado no afirma que el código esté publicado o integrado.

## Acción solicitada

- EDAIN 01: confirmar que el cliente Gateway que participará en P1 utiliza la misma representación de metadatos y coordinar los parámetros sintéticos compatibles con EDAIN 05; no cambiar unilateralmente el contrato compartido.
- EDAIN 05: incorporar el host Authority al harness local desechable, repetir P1 con el cliente Gateway real y la Authority corregida, incluyendo GET y cancelacion con headers, y registrar evidencias de transporte, autorizacion, consulta y cancelacion. Confirmar separadamente P1 PASS o los bloqueos encontrados.
- EDAIN 00: mantener la coordinación del objetivo G1; este HANDOFF no solicita una nueva decisión arquitectónica ni un cambio de gate.

El README de laboratorio, los comandos exactos de build y los parámetros de certificados y persistencia se entregan por el canal privado de ingeniería. Sin pruebas interhost, provisioning, cambios de red, Scheduler/Jobs ni despliegues LIVE. G0 CLOSED; G1 LOCAL ONLY; G2-G4 NOT AUTHORIZED.
