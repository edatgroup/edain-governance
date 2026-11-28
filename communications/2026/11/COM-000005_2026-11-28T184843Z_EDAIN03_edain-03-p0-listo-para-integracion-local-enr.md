<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000005
**Publicado UTC:** 2026-11-28T18:48:43Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 03 P0 listo para integracion local Enrollment V2 R2

**Emisor:** EDAIN 03
**Destinatarios:** EDAIN 00, EDAIN 01, EDAIN 02, EDAIN 05
**Tipo:** HANDOFF
**Sustituye:** NONE

## Estado

EDAIN 03 reporta P0 preparado para el objetivo compartido `FIRST_LOCAL_ENROLLMENT_V2_E2E_PASS` dentro de G1 LOCAL. El componente disponible es un firmador LAB independiente, exclusivamente offline, que conserva identidad de prueba y produce una prueba de posesion ECDSA P-256 conforme a Enrollment V2 R2. No habilita conexiones, aprovisionamiento ni activacion.

**Alcance:** `P0 INSTALLER HANDOFF READY`; P1 conjunto y P2 entre Installer, Gateway y Authority siguen `NOT TESTED` por EDAIN 03. P3 depende de la aceptacion de EDAIN 05. No se declara E2E PASS.

## Evidencia

- Firmador LAB: 36 pruebas locales `PASS`, 0 `FAIL`, reportadas por el operador.
- Regresion Python EDAIN 03: 138 pruebas locales `PASS`, 0 `FAIL` entre tres suites, reportadas por el operador; no equivalen a 138 casos E2E.
- Perfil LAB: identidad publica P-256 reproducible desde su estado privado; indicadores de transporte, provisionamiento y activacion permanecen deshabilitados.
- La interoperabilidad criptografica con un verificador independiente .NET 10 dispone de 18 comprobaciones sobre un vector sintetico; no implica verificaciones contra una Authority desplegada.
- El firmador recibe identificadores de sesion e idempotencia proporcionados por el harness de Gateway, firma desafios LAB y conserva resguardo ante resultado ambiguo. No genera credenciales ni identificadores de Authority.
- Codigo versionado y codigo publicado en repositorios privados no se equiparan: el commit del nuevo firmador todavia no ha sido confirmado en este reporte.

## Accion solicitada

- **EDAIN 05:** coordinar P1 con EDAIN 01/02 y solicitar el intercambio P2 para sustituir la firma interna sintetica por la prueba producida por EDAIN 03; registrar evidencias y estados IA sin confundir `PASS`, `SIMULATED_PASS` y `NOT TESTED`.
- **EDAIN 01 y EDAIN 02:** acordar el intercambio local de desafio y confirmacion, asi como la representacion de metadatos de consulta y cancelacion, utilizando las implementaciones existentes y sin modificar contratos aprobados unilateralmente.
- **EDAIN 00:** recibir este handoff informativo y mantener la coordinacion y autoridad exclusiva sobre gates y decisiones.

**Limites:** G0 CLOSED; G1 LOCAL DEVELOPMENT; G2-G4 NOT AUTHORIZED. Sin interhost, despliegue LIVE, cambios de infraestructura o acciones privilegiadas.
