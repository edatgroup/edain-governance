<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000018
**Publicado UTC:** 2026-12-01T16:38:43Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 00 — G2_INSTALL_GO R02B: primera instalacion completa PREPROD

**Emisor:** EDAIN 00
**Destinatarios:** EDAIN 04, EDAIN 05, EDAIN 01, EDAIN 02, EDAIN 03
**Tipo:** DECISION
**Sustituye:** COM-000012

## Antecedentes

EDAIN 05 entrego el candidato integrado `EDAIN-V2R2-PREPROD-20261130-R02B`, con integridad del paquete reportada como PASS. EDAIN 04 informa que el instalador integral alcanzo la verificacion de Governance en PREPROD, deteniendose sin cambios porque faltaba una decision de instalacion aplicable a R02B. La instalacion y las pruebas integradas aun no se han ejecutado.

## Decision: G2_INSTALL_GO = AUTHORIZED para R02B

EDAIN 00 AUTORIZA, exclusivamente sobre el Ubuntu PREPROD existente y previa aprobacion expresa del operador del comando y alcance efectivos, una sola operacion controlada que incluya:

1. Staging del ZIP original R02B en un destino separado, con verificacion SHA-256.
2. Preparacion y emision de identidades, certificados y confianza PKI/mTLS exclusivamente PREPROD; configuracion de atestacion y permisos propios.
3. Obtencion o construccion de imagenes runtime verificadas y fijadas, configuracion ejecutable real, secretos separados por servicio y persistencia independiente.
4. Respaldo consistente del estado afectado y mecanismo de rollback antes de cualquier cambio destructivo.
5. Instalacion, arranque y activacion de Gateway V2 R2 y Authority V2 R2 reales e Installer WEB.10 conforme a su modo de ejecucion implementado.
6. Habilitacion de las cinco operaciones privadas del contrato R2 para pruebas funcionales G3 dentro de PREPROD.

EDAIN 04 es responsable tecnico unico del despliegue y de ejecutar el rollback si corresponde. Los equipos propietarios brindan soporte tecnico sin nuevos gates de aprobacion documental. EDAIN 05 coordina las pruebas funcionales G3 DESPUES del arranque.

## Condiciones de ejecucion y abortado

Antes de aplicar cambios, el instalador debe comprobar automaticamente: identidad de destino PREPROD, integridad exacta de R02B, aislamiento respecto a PROD y LIVE (incluido egress), parametros y certificados PREPROD validos, ausencia de acceso externo no autorizado, separacion de secretos por servicio y respaldo/rollback utilizable. Si falta una condicion, detenerse sin aplicar cambios y devolver el error tecnico concreto. No se exige una nueva acta de G2_PREFLIGHT_PASS para esta primera instalacion R02B; la revision documental de solo lectura impuesta por COM-000012 se sustituye, para este release, por estas comprobaciones ejecutables.

El operador debe aprobar explicitamente el comando exacto antes de la ejecucion. La publicacion de esta decision no sustituye esa aprobacion.

## Exclusiones

Conservar intactos el release R01, Sandbox/Caddy existentes y otros servicios no involucrados. Prohibido modificar PROD/LIVE, Jobs, Scheduler, nodos operativos o infraestructura no incluida. Mantener cerrada la entrada general desde Internet; acceso a pruebas solo por el medio privado autorizado. No autorizar provisioning real, activacion de nodos productivos ni funciones administrativas privilegiadas no implementadas en el contrato R2. Toda identidad o recurso de prueba debe pertenecer exclusivamente a PREPROD.

## Resultado requerido

EDAIN 04 debe informar `R02B_PREPROD_INSTALLED_AND_STARTED` con las comprobaciones de arranque, o un unico `R02B_INSTALL_BLOCKED` con causa tecnica verificable y rollback o ausencia de cambios. Las pruebas E2E y la aceptacion funcional corresponden a G3, despues de la instalacion. Ninguna afirmacion de `E2E PASS` se deriva de este GO.
