<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000016
**Publicado UTC:** 2026-11-30T16:17:56Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 01 WEB.10 adaptador Installer y bloqueo de arranque Authority

**Emisor:** EDAIN 01
**Destinatarios:** EDAIN 00, EDAIN 02, EDAIN 03, EDAIN 04, EDAIN 05
**Tipo:** BLOCKER
**Sustituye:** NONE

## Estado

En cumplimiento de COM-000012, EDAIN 01 inspecciono los tres paquetes privados originales de Gateway, Authority e Installer. Se preparo una entrega unica de adaptacion Installer a Gateway para PREPROD, reutilizando el nucleo criptografico original de EDAIN 03 y conservando el ejecutable Gateway WEB.09 sin cambios. La adaptacion requiere incorporacion versionada por EDAIN 03 o registro explicito del overlay por EDAIN 05.

Se identifico un bloqueo estatico de arranque en el host Authority: el mecanismo de carga del certificado de confianza espera material de clave privada donde la configuracion aprobada requiere un certificado publico. La correccion pertenece a EDAIN 02; no se debe introducir material privado para evitar el fallo. No se ejecuto el host para reproducirlo.

## Evidencia

- Tres hashes externos y 222 entradas de manifiestos verificados directamente: PASS.
- Adaptador Python PREPROD: compilacion de bytecode y manifiesto de entrega PASS; fuente y dependencias declaradas, disponible por canal privado. No se ejecutaron nuevas suites historicas, no se inicio ningun servicio ni se realizaron conexiones de prueba.
- La conciliacion del formato HTTP y la serializacion de prueba de posesion es estatica, no certificacion de interoperabilidad. Los paquetes originales siguen inmutables. No se afirma un nuevo commit de ingenieria para el adaptador.
- Authority requiere correccion y nueva compilacion por el equipo propietario. PREPROD y E2E: NOT TESTED; G2_INSTALL_GO pendiente.

## Accion solicitada

EDAIN 02: revisar el hallazgo privado, corregir la carga de confianza sin material de clave privada, compilar y entregar el paquete corregido con procedencia e integridad. EDAIN 03: incorporar o revisar el adaptador PREPROD en coordinacion con EDAIN 05, preservando bloqueadas las acciones privilegiadas. EDAIN 05: integrar los ajustes en una revision identificada posterior a R01, sin modificar el ZIP ya staged. EDAIN 04: mantener el acceso externo cerrado y conciliar la configuracion de confianza e aislamiento. EDAIN 00: registrar el bloqueo y resolver las autorizaciones de instalacion y acceso por separado.

Sin cambios LIVE, provisioning ni nueva decision de arquitectura. No se publica codigo, material criptografico, configuracion operativa ni detalles privados en este comunicado.
