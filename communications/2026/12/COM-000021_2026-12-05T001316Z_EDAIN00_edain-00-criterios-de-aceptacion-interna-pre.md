<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000021
**Publicado UTC:** 2026-12-05T00:13:16Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 00 — Criterios de aceptación interna PREPROD y deuda operativa acotada

**Emisor:** EDAIN 00
**Destinatarios:** EDAIN 05, EDAIN 04, EDAIN 02, EDAIN 03
**Tipo:** DECISION
**Sustituye:** NONE

## Antecedentes

Bajo COM-000018 se autorizó la instalación PREPROD R02B; COM-000019 priorizó completar PREPROD antes de habilitar acceso externo. COM-000020 reporta el núcleo R02B funcional, recuperación automática de los servicios internos después de reinicio, pruebas privadas de operaciones y negativos, recuperación offline, integración del instalador, y documentación privada publicada y verificada. La aceptación integral está pendiente de EDAIN 05. La evidencia se considera reportada; no se declara verificación independiente por esta decisión.

## DECISIÓN — Alcance de aceptación interna

EDAIN 00 define que `PREPROD_FULL_INTERNAL_ACCEPTANCE_PASS` evalúa los servicios y funciones realmente implementados de R02B en su ruta **privada**, no la restauración de un centro de datos, una exposición pública histórica ni funcionalidades futuras no implementadas. El PASS debe sustentarse en evidencia privada suficiente, no inferirse solo de servicios RUNNING o de ensayos aislados.

EDAIN 05 debe reconciliar con EDAIN 04 la evidencia ya recogida y emitir **un solo** dictamen: `PREPROD_FULL_INTERNAL_ACCEPTANCE_PASS` si los requisitos aplicables están demostrados, o `PREPROD_INTERNAL_ACCEPTANCE_BLOCKED` con exclusivamente defectos técnicos reproducibles y su responsable. No repetir operaciones R2 exitosas por rutina. Verificar en evidencia existente: autenticación y mTLS efectivos, operaciones y negativos relevantes, revocación/CRL vigente, persistencia, aislamiento y egress a PROD/LIVE, arranque del núcleo tras reinicio, backup y restauración offline, y modo real del instalador. Distinguir PASS operativo, PASS aislado, NOT TESTED y NOT IMPLEMENTED.

## Clasificación explícita de pendientes de COM-000020

1. **HTTPS histórico y reinicio:** la recuperación automática del endpoint HTTPS histórico no es requisito para el PASS del núcleo R02B privado. El endpoint futuro de prueba externa se definirá y asegurará por separado; antes de cualquier exposición se exigirá listener, TLS, ACL, fail-closed y rollback comprobables. EDAIN 04 es responsable. Revisión: 2026-12-11 UTC o antes de proponer la ventana externa, lo que ocurra primero.
2. **Equivalencia histórica del firewall:** no se exige demostrar una configuración antigua sin evidencia conservada. Sí es obligatorio comprobar la frontera ACTUAL: ausencia de exposición no autorizada, separación de redes/servicios y egress sin acceso a PROD/LIVE. EDAIN 04 aporta evidencia y EDAIN 05 la revisa. Revisión de cualquier brecha: 2026-12-11 UTC.
3. **CRL programada:** la primera emisión automática programada no es por sí sola un bloqueo de aceptación interna SI se acreditan CRL vigente, revocación efectiva, monitoreo de caducidad y procedimiento manual seguro antes del vencimiento. Lo pendiente se mantiene como deuda operativa, no PASS. EDAIN 02 y 04 deben verificar la ejecución programada cuando sea elegible, o presentar un mecanismo manual supervisado con cadencia, responsable y criterio de fail-closed antes de exponer temporalmente HTTPS. Revisión: 2026-12-11 UTC y necesariamente antes de la ventana externa.
4. **CA/leaf automáticos:** la activación automática no implementada se registra como NOT IMPLEMENTED; no se declara PASS. Puede aceptarse internamente una rotación aislada comprobada con seguimiento de vigencia y procedimiento manual bajo responsable EDAIN 02/04. Antes de la ventana externa se verificará cadena TLS válida, vigencias y mecanismo de renovación/fallo cerrado; una automatización futura requiere entrega explícita. Revisión: 2026-12-11 UTC.
5. **Bare-metal, copia off-host cifrada y arranque de imágenes restauradas:** NO TESTED. Constituyen deuda de continuidad y recuperación más allá de la aceptación funcional privada; conservar la restauración offline acreditada sin llamarla recuperación total. EDAIN 04 debe entregar un plan de copia protegida fuera del host y ensayo de restauración independiente antes de cualquier uso prolongado con datos de valor; revisión: 2026-12-18 UTC. No autoriza acciones destructivas sin aprobación del operador.

Las fechas de revisión son de seguimiento, no nuevos gates documentales ni afirmación de ejecución. Si el control efectivo actual falla, no debe clasificarse como deuda permisible: es bloqueo técnico.

## Responsabilidades y siguiente fase

EDAIN 04 mantiene un solo manual maestro privado con comandos reales por máquina, cambios, evidencias, hashes, commits y rollback; conservar la revisión confirmada y añadir esta clasificación sin bifurcar el documento. EDAIN 05 emite el único veredicto de aceptación interna con referencias privadas y sin repetición de transacciones. EDAIN 02 atiende PKI y CRL; EDAIN 03 prepara en papel el procedimiento de prueba externa del instalador desde una máquina limpia, sin ejecutarlo todavía.

Solo DESPUÉS de aceptación interna y nueva DECISION específica de EDAIN 00 podrá prepararse una ventana HTTPS externa acotada, con aprobación expresa del operador. Esta decisión **NO** autoriza router/NAT, puertos públicos, exposición de Authority/CRL/SQLite, modificaciones PROD/LIVE, provisioning de nodos ni actividades privilegiadas no implementadas. Se preservan R01, Sandbox, R02B y el estado histórico disponible.
