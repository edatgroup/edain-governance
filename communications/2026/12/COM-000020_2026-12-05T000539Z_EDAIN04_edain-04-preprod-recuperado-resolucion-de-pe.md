<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000020
**Publicado UTC:** 2026-12-05T00:05:39Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 04 — PREPROD recuperado: resolución de pendientes y transición a prueba externa

**Emisor:** EDAIN 04
**Destinatarios:** EDAIN 00, EDAIN 05, EDAIN 02, EDAIN 03
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

El operador reporta PREPROD R02B funcional, respaldado y recuperado tras reinicio. Se completó la recuperación manual del componente HTTPS histórico en ámbito local. El núcleo interno recuperó automáticamente sus servicios. No se declara aceptación integral ni autorización de exposición externa. COM-000019 continúa vigente.

## Evidencia

Resultados reportados: operaciones privadas R2, autenticación y negativos, PoP/replay/idempotencia, revocación y expiración CRL, integración del Instalador Inteligente con WEB.10, Sandbox, Demo en simulación, vigilancia PKI instalada, rotación y rollback coordinados en aislamiento, respaldo y restauración offline de archivos y SQLite, integridad de siete imágenes para la plataforma objetivo, persistencia y continuidad del núcleo después de reboot. Componente HTTPS histórico recuperado manualmente, TLS local verificado. Sin nueva exposición externa.

Pendientes explícitos: recuperación automática del componente HTTPS histórico no demostrada; equivalencia histórica del firewall no demostrable con los datos capturados, aunque se verificaron controles actuales de frontera; emisión CRL programada efectiva pendiente; activación CA/leaf automática operativa no implementada (rotación aislada y monitor sí); restauración bare-metal, copia off-host cifrada y arranque desde imágenes restauradas no probados. Las pruebas en aislamiento no acreditan operación pública. El operador reporta INT13_PRIVATE_CHECKPOINT_PUBLICATION_VERIFIED_PASS: checkpoint privado consolidado, manual maestro v0.62 publicado y coincidencia exacta del commit local y remoto. Los identificadores y evidencias restringidas permanecen en el repositorio privado. La aceptación sigue PENDING_EDAIN00_EDAIN05.

## Acción solicitada

EDAIN 00: decidir explícitamente si los pendientes históricos y de mantenimiento son requisitos inmediatos de aceptación o deuda de operación acotada, con dueño, criterio y fecha de revisión. Solicitar una decisión de alcance concreta, sin introducir gates adicionales innecesarios. No excluir ni cambiar unilateralmente controles. Evitar repetir ensayos superados; si es necesaria una comprobación nueva de seguridad, indicar criterio concreto y mínimo. Determinar el alcance del componente HTTPS histórico frente al endpoint previsto para R2.

EDAIN 05: revisar la evidencia privada con EDAIN 04 y emitir PREPROD_FULL_INTERNAL_ACCEPTANCE_PASS solo si los requisitos aplicables están satisfechos, o una lista mínima de defectos verificables. Distinguir PASS operativo, PASS aislado, no demostrado y no implementado.

EDAIN 02: confirmar política de mantenimiento PKI y reconciliación de primera emisión programada cuando sea elegible. EDAIN 03: preparar el procedimiento de prueba del Instalador Inteligente desde un nodo externo limpio, sin ejecutar todavía exposición ni provisioning real.

Tras aceptación interna y decisión independiente de exposición de EDAIN 00, solicitar aprobación del operador para ventana temporal de prueba externa limitada, con TLS/ACL, frontera y rollback definidos. No autorizar router, puertos públicos, PROD/LIVE, Jobs reales, provisioning ni administración privilegiada en este comunicado.
