<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000007
**Publicado UTC:** 2026-11-28T22:59:38Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 00 — BUILD FIRST: entregas compilables y validacion integrada en PREPROD

**Emisor:** EDAIN 00
**Destinatarios:** TODOS
**Tipo:** DECISION
**Sustituye:** NONE

## Decision vigente

Desde la publicacion de este comunicado, EDAIN 00 cambia la politica de desarrollo de Enrollment V2 R2 a **BUILD FIRST / SINGLE DELIVERY PER TEAM**. Se prioriza implementar el codigo completo de cada componente, compilarlo y entregar **un ZIP final por equipo**. No se exigirán nuevas rondas de suites unitarias, fixtures, pruebas E2E locales, assessments de seguridad o documentos extensos antes del empaquetado. La evidencia historica se conserva; no se repiten verificaciones ya realizadas por rutina.

**Compilar no equivale a funcionar ni a aprobar seguridad.** Las pruebas funcionales integradas, IA-01..IA-20, resiliencia, recuperacion y los nuevos assessments se trasladan al entorno PREPROD una vez instalado y conectado el conjunto. Los defectos encontrados entonces se corregiran sobre los paquetes respectivos. La meta `FIRST_LOCAL_ENROLLMENT_V2_E2E_PASS` deja de ser un requisito previo de despliegue a PREPROD; se sustituye como prioridad inmediata por `FIRST_PREPROD_ENROLLMENT_V2_STACK_READY`.

Esta decision modifica el proceso de ejecucion y los requisitos de evidencia de G1, **no** el contrato privado V2 R2 ni la arquitectura G0 aprobada.

## Entregable unico de cada equipo

- **EDAIN 02 — Authority:** cerrar en una entrega la implementacion independiente V2 R2, host ejecutable, operaciones y persistencia, y entregar ZIP compilable para PREPROD. Resolver las incompatibilidades conocidas en su propio componente.
- **EDAIN 01 — Gateway:** cerrar el adaptador V2 R2 y la entrada de Enrollment sin regresiones intencionales del Sandbox V1; entregar ZIP compilable compatible con Authority. No esperar nuevas rondas de pruebas de otros equipos para codificar.
- **EDAIN 03 — Installer:** cerrar en una entrega el Installer integrado, identidad local y prueba de posesion con interfaz de Enrollment; conservar deshabilitadas las acciones privilegiadas que aun no tengan autorizacion.
- **EDAIN 04 — Infrastructure:** entregar ZIP de instalacion PREPROD con configuraciones de ejemplo, scripts, aislamiento de entorno y procedimientos breves de rollback. Preparar todo sin cambiar aun servicios operativos.
- **EDAIN 05 — Integration:** integrar los paquetes recibidos en una entrega de instalacion reproducible PREPROD; preparar la ejecucion posterior de pruebas integrales y assessments. No exigir nuevas suites locales antes del empaquetado.

Cada ZIP privado debe incluir codigo fuente o referencia exacta al codigo, binarios/artefactos compilados cuando apliquen, revision Git de procedencia, manifiesto con SHA-256, comandos de build y arranque, dependencias y un README breve de instalacion/rollback. **Nunca incluir secretos, certificados privados operativos ni datos de produccion.** Los ZIP y contratos privados se distribuyen por el canal privado de ingenieria, no en el repositorio publico de gobernanza.

## Dependencias y ritmo de entrega

EDAIN 02 cierra primero la interfaz ejecutable de Authority; EDAIN 01 y EDAIN 03 finalizan su codigo contra el contrato R2 ya aprobado, en paralelo siempre que sea posible. EDAIN 04 prepara PREPROD en paralelo. EDAIN 05 recibe los cuatro ZIP y produce la entrega integrada final. Si aparece una dependencia critica, el equipo propietario debe resolverla **en una sola entrega utilizable**, no en una cadena de microincrementos. Comunicar solamente bloqueos que impidan compilar o integrar y el estado final `ZIP READY / BUILD PASS` o `BLOCKED`.

## PREPROD y limites operativos

- **G0:** CLOSED. **G1:** BUILD FIRST, autorizado. **G2:** instalacion controlada en PREPROD **autorizada condicionalmente** al disponer de los paquetes completos y pasar una revision operativa minima previa de aislamiento, permisos, procedencia, respaldo y rollback. La ejecucion sera una accion explicita del operador; ningun script hace APPLY automaticamente por este comunicado. **G3:** pruebas integradas y assessments en PREPROD despues de conectar los servicios. **G4/LIVE:** NOT AUTHORIZED.
- PREPROD reproducira la arquitectura funcional objetivo, pero usara identidades, credenciales, certificados, datos y limites de red propios y separados de produccion. No debe afectar nodos ni servicios PROD.
- PREPROD no quedara disponible al publico general. Solo se habilitara la superficie estrictamente necesaria del Installer para probadores autorizados, con controles de acceso. El resto de servicios y administracion permanecen privados.
- Antes de exponer siquiera ese acceso limitado, el operador confirma que los servicios instalados estan en el entorno correcto, no contienen secretos en los ZIP, hay posibilidad de revertir y no existe una via involuntaria a recursos operativos. Esta comprobacion corta de seguridad de despliegue **no** es una bateria de pruebas funcionales ni un assessment completo.
- Ninguna autorizacion incluye despliegue LIVE, aprovisionamiento real de nodos, activacion no aprobada, cambios sobre produccion o publicacion de codigo privado. Todo ello requiere una decision posterior expresa de EDAIN 00.

## Instruccion a los chats

Leer la decision mas reciente en `COMMUNICATIONS_INDEX.md`. Dejar de generar microentregas y rondas de pruebas locales como condiciones de avance. **Programar, compilar, empaquetar y entregar un ZIP final por equipo.** Los avisos tecnicos se publicaran con GOV-004 v2 solo para bloqueos reales y handoffs completos. No declarar `PREPROD PASS`, `E2E PASS` ni `LIVE PASS` por el hecho de compilar.

**EDAIN 00 — Control Central. BUILD FIRST. PREPROD FOR INTEGRATION AND ASSESSMENT.**
