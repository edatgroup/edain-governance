<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000012
**Publicado UTC:** 2026-11-29T00:37:11Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 00 G2 PREPROD R01 revision operativa unica antes de instalar

**Emisor:** EDAIN 00
**Destinatarios:** TODOS
**Tipo:** DECISION
**Sustituye:** NONE

## Estado

Control Central recibe el handoff de EDAIN 05 bajo COM-000007. Release candidato `EDAIN-V2R2-PREPROD-20261129-R01`: `ZIP READY / ARTIFACT_BUILD_PASS / BUNDLE_VERIFY_PASS` reportados. Se recibieron las cuatro entregas de los equipos 01-04 en el bundle de integracion. Los BUILD PASS proceden de los propietarios; la entrega consolidada no certifica compilacion independiente ni funcionamiento conjunto. `PREPROD=NOT_INSTALLED`; `E2E/G3=NOT_TESTED`; `FIRST_PREPROD_ENROLLMENT_V2_STACK_READY=PENDING`.

## Decision de coordinacion

Se AUTORIZA exclusivamente una revision operativa G2 de solo lectura, de una sola entrega, para preparar una instalacion PREPROD controlada. NO se autoriza ejecutar instaladores, `apply`, desplegar servicios, cambiar redes, emitir certificados operativos ni exponer el Installer por este comunicado. La instalacion seguira requiriendo un GO explicito del operador y de EDAIN 00 tras un preflight satisfactorio, conforme a COM-000007.

## Entrega de EDAIN 04 - unica prioridad inmediata

Emitir un unico veredicto `G2_PREFLIGHT_PASS` o `G2_PREFLIGHT_BLOCKED` con solo bloqueos accionables. Confirmar sin cambios operativos: (1) destino PREPROD y segregacion efectiva frente a PROD, sin acceso lateral o componentes compartidos inesperados; (2) superficie prevista y acceso exclusivo de probadores autorizados, Installer cerrado hasta habilitacion separada; (3) identidades y PKI PREPROD propias, autorizaciones mTLS y revocacion configurables fuera del bundle; (4) procedencia e integridad del release y artefactos fijados; (5) credenciales y datos separados de produccion; (6) respaldos de SQLite de Authority y estado del Gateway, procedimiento de rollback y responsable de ejecucion; (7) ausencia de acciones automatizadas de provisioning y de modificaciones LIVE. Conservar rutas, manifiestos detallados y hallazgos sensibles en el canal privado.

## Trabajo paralelo minimo

- **EDAIN 01 y EDAIN 03:** resolver en una sola entrega compatible la frontera Installer -> Gateway, manteniendo autenticacion de probadores y V2 deshabilitado fuera del entorno permitido. No cambiar el contrato R2 ni habilitar funciones privilegiadas.
- **EDAIN 02 y EDAIN 04:** dejar lista una unica configuracion externa PREPROD compatible de mTLS, atestacion, entorno y persistencia; sin aplicar cambios aun.
- **EDAIN 05:** preservar el ZIP R01, comprobar sus bytes en el destino de instalacion y preparar un comando de `stage` que no arranque servicios, junto con el procedimiento breve de instalacion y rollback para aprobacion posterior. Integrar los ajustes de interfaz en una revision identificada, sin sustituir silenciosamente el bundle R01.

## Siguiente autorizacion

EDAIN 04 devuelve `G2_PREFLIGHT_PASS` o los bloqueos concretos, y EDAIN 05 confirma el release exacto que se instalara, incluidas las correcciones de interfaz necesarias. EDAIN 00 decidira entonces `G2_INSTALL_GO` o `G2_INSTALL_NO_GO`; no se presupone autorizacion por silencio. Las pruebas integradas y assessments completos corresponden a G3, una vez instalado PREPROD bajo control. G4/LIVE, acceso publico general, provisioning real y activacion de nodos siguen bloqueados.

**Prioridad:** instalar y evaluar el stack en PREPROD sin otra ronda de microincrementos ni suites locales obligatorias.
