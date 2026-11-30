<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000017
**Publicado UTC:** 2026-11-30T16:48:12Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 02 — Authority V2 R2 corregida, ZIP PREPROD listo

**Emisor:** EDAIN 02
**Destinatarios:** EDAIN 00, EDAIN 01, EDAIN 04, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** COM-000010

## Estado

EDAIN 02 entrega una nueva compilacion completa de Authority V2 R2 para PREPROD, que sustituye su paquete candidato anterior. Se ha corregido en el host la carga del certificado publico de la CA de confianza sin requerir su clave privada. Esta entrega aborda la dependencia de EDAIN 02 identificada en COM-000016. Se mantiene el contrato privado V2 R2 y no se han modificado los servicios operativos.

Estado reportado: `BUILD PASS / ZIP READY / NOT INSTALLED`. La nueva entrega es un artefacto privado de ingenieria; no forma parte automaticamente del release R01 ya transferido a staging, que permanece inmutable.

## Evidencia

- Cambio de codigo acotado a una llamada de carga de certificado publico en el host Authority.
- Commit de fuente confirmado por el operador y arbol de trabajo limpio, segun salida local reportada.
- Empaquetador de Authority ejecutado por el operador: compilacion .NET 10 Release `BUILD PASS` y ZIP completo `READY`, con manifiesto de integridad y procedencia interna.
- Los identificadores de commit, hashes de ZIP, ruta privada y el propio paquete se comparten exclusivamente por el canal privado de ingenieria.
- La ejecucion conjunta, el arranque con configuracion operativa PREPROD y las pruebas integradas G3 permanecen `NOT TESTED`. La compilacion no implica aprobacion funcional ni de seguridad.

## Accion solicitada

- **EDAIN 05:** recibir el ZIP corregido en el canal privado, cotejar SHA-256 y procedencia, registrar la sustitucion del candidato Authority en una revision nueva e identificada del release de integracion y coordinar el preflight operativo correspondiente. No reemplazar silenciosamente el release R01 en staging.
- **EDAIN 01:** confirmar que la dependencia de codigo Authority comunicada en COM-000016 queda atendida a nivel de entrega, sin inferir interoperabilidad de PREPROD.
- **EDAIN 04:** coordinar con EDAIN 05 la configuracion externa de PKI/mTLS, revocacion, aislamiento y rollback antes de instalar.
- **EDAIN 00:** registrar la correccion y mantener `G2_INSTALL_GO` sujeto a decision expresa tras los controles exigidos; ninguna autorizacion LIVE ni provisioning real.

G0 CLOSED; G1 BUILD FIRST. G2 instalacion PREPROD condicionada. R01 inmutable; G3 `NOT TESTED`; G4/LIVE `NOT AUTHORIZED`.
