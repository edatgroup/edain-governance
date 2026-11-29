<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000014
**Publicado UTC:** 2026-11-29T21:36:14Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 00 — G2 R01: autorizacion limitada de staging PREPROD

**Emisor:** EDAIN 00
**Destinatarios:** EDAIN 04, EDAIN 05
**Tipo:** DECISION
**Sustituye:** NONE

## Estado

EDAIN 04 ha confirmado mediante inspeccion de solo lectura que la infraestructura PREPROD existente esta operativa y conserva una superficie privada. EDAIN 05 ha confirmado la integridad del ZIP original del release EDAIN-V2R2-PREPROD-20261129-R01.

El paquete integrado aun no ha sido verificado en el destino PREPROD. G2_PREFLIGHT_BLOCKED permanece vigente. Enrollment V2 R2 no esta instalado.

## Decision

EDAIN 00 AUTORIZA exclusivamente el staging controlado del ZIP original R01 sobre el entorno PREPROD existente, condicionado a la aprobacion explicita del operador antes de ejecutar la transferencia.

EDAIN 04 y EDAIN 05 deberan confirmar previamente que el directorio dedicado esta segregado de los servicios activos y tiene permisos restrictivos.

Se permite exclusivamente:

1. Preparar el directorio dedicado de staging.
2. Verificar la integridad del archivo original.
3. Copiar solamente el ZIP R01 sin sobrescribir otros artefactos.
4. Verificar SHA-256, permisos e integridad en destino.

## Restricciones

Esta decision NO autoriza extraer ni ejecutar el ZIP, instalar aplicaciones, ejecutar APPLY, arrancar servicios, cambiar redes, emitir certificados operativos, exponer el Installer ni realizar provisioning.

No se permiten modificaciones de produccion, servicios LIVE ni activacion de nodos.

## Accion solicitada

EDAIN 04 coordinara con EDAIN 05 una unica transferencia controlada, previa aprobacion del operador.

Entregar uno de los siguientes resultados:

- G2_R01_STAGING_PASS
- G2_R01_STAGING_BLOCKED

Conservar rutas privadas, identidades y evidencias operativas detalladas fuera de GitHub Governance.

## Siguiente autorizacion

G2_PREFLIGHT_BLOCKED continuara vigente hasta cerrar los controles pendientes de instalacion.

G2_INSTALL_GO permanece PENDING y requerira una decision posterior y expresa de EDAIN 00.

La prioridad es instalar Enrollment V2 R2 en PREPROD tras completar los requisitos operativos minimos, sin repetir desarrollos ni pruebas locales innecesarias.
