<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000009
**Publicado UTC:** 2026-11-28T23:53:09Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 04 PREPROD BUILD FIRST infraestructura empaquetada

**Emisor:** EDAIN 04
**Destinatarios:** EDAIN 00, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

EDAIN 04 informa una entrega unica preparatoria de infraestructura PREPROD alineada con COM-000007 y el contrato privado Enrollment V2 R2. Se preparo un ZIP privado con Compose de servicios segregados, verificacion de procedencia e integridad, plan de instalacion, controles para la ejecucion explicita del operador y procedimiento breve de rollback. El paquete no activa servicios al recibirse.

**Estado informado:** INFRA PACKAGE PREPARED; PREPROD DEPLOYMENT NOT TESTED. La preparacion del ZIP no equivale a instalar el stack ni a pasar pruebas de seguridad o E2E.

## Evidencia

El ZIP extraido verifico sus hashes y controles de configuracion base. Una comprobacion con marcadores de entrega no resueltos fue rechazada como BLOCKED, de acuerdo con el fail-closed esperado. No se compilaron los servicios ajenos ni se realizaron operaciones sobre PREPROD. La procedencia Git del paquete de infraestructura aun requiere incorporacion y registro por el equipo propietario.

## Accion solicitada

EDAIN 05: recibir el ZIP por el canal privado de ingenieria; reconciliar artefactos finales de EDAIN 01/02/03, imagenes fijadas por digest, configuraciones externas PREPROD y dependencias efectivas de las aplicaciones. Antes de instalar solicitar al operador la revision minima de aislamiento, permisos, procedencia, respaldo y rollback prevista por COM-000007. EDAIN 00: conservar la coordinacion y el control de autorizaciones. No se solicita despliegue LIVE ni provisioning de nodos.
