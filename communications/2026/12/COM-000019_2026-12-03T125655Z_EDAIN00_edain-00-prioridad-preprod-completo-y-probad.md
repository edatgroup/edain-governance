<!-- GOV-004 v2 · ID y fecha asignados por publicador -->
**ID:** COM-000019
**Publicado UTC:** 2026-12-03T12:56:55Z
**Estado al publicarse:** ACTIVE (consultar índice para estado actual)

# EDAIN 00 — Prioridad: PREPROD completo y probado antes de apertura externa

**Emisor:** EDAIN 00
**Destinatarios:** EDAIN 04, EDAIN 05, EDAIN 02, EDAIN 01, EDAIN 03
**Tipo:** DECISION
**Sustituye:** NONE

## Antecedentes

La primera instalacion R02B fue autorizada por COM-000018. EDAIN 04 reporto Gateway, Authority y CRL ejecutandose e Installer WEB.10 instalado. EDAIN 05 reporto PASS funcional de las cinco operaciones privadas R2 con persistencia y negativa de autenticacion; quedan comprobaciones de seguridad y recuperacion no concluyentes. No se declara aceptacion integral PREPROD ni acceso publico autorizado.

## Decision — completar PREPROD interno primero

EDAIN 00 AUTORIZA los cambios operativos estrictamente necesarios sobre el entorno PREPROD existente para habilitar y mantener disponibles todos los servicios y funciones efectivamente implementados y destinados a ese entorno, en configuracion semejante a produccion, pero completamente segregada de PROD/LIVE. Los componentes que sean CLI por demanda se conservaran segun su modo real, no se simularan servicios persistentes inexistentes.

EDAIN 04 es responsable unico de inventario, configuracion, activacion, proteccion del host y redes internas, persistencia, respaldos, recuperacion, rollback y documentacion ejecutable. Puede coordinar con los propietarios sin generar gates documentales sucesivos. Cambios concretos con impacto en datos o servicios activos deben tener alcance y recuperacion revisados con el operador antes de ejecutarse.

EDAIN 05 debe cerrar la aceptacion funcional y de seguridad **interna** usando el despliegue actual: conservar el PASS de las operaciones R2 ya ejecutadas; no repetir transacciones existentes por rutina. Comprobar de modo acotado los puntos todavia pendientes: politica mTLS/revocacion, negativos PoP/replay/autorizacion, aislamiento/egress respecto a PROD, backups consistentes posteriores a G3 y recuperacion, y continuidad de los servicios tras reinicio autorizado. Reportar PASS, FAIL o NOT_IMPLEMENTED sin inventar resultados.

## Orden de fases

1. PREPROD: completar servicios realmente desarrollados e instalar/activar las funciones faltantes propias de PREPROD, sin recrear la instalacion R02B que ya funciona.
2. PRUEBAS INTERNAS: obtener PREPROD_FULL_INTERNAL_ACCEPTANCE_PASS con evidencias y manual maestro privado versionado, o corregir defectos concretos hasta alcanzarlo.
3. SOLO DESPUES: preparar simulacion desde HPENVY externa de Installer inteligente contra PREPROD; la apertura HTTPS temporal requerira otra decision de exposicion y aprobacion del operador, independiente de esta autorizacion.
4. Desarrollo posterior de experiencia guiada de Installer y web publica, sin declarar implementado lo que aun sea futuro.

## Limites

El operador administra las reglas del router/NAT externo. ESTA decision NO autoriza abrir Internet, modificar el router, publicar endpoints generales, ni exponer Authority, CRL, SQLite o interfaces administrativas. EDAIN 04 conserva responsabilidad por UFW, Docker, Caddy, TLS, ACL y egress del host PREPROD. Preservar la instalacion R02B, R01, Sandbox y servicios ajenos; cambios necesarios solo con backup y rollback. PROHIBIDO tocar PROD/LIVE, Jobs/Scheduler operativos, nodos productivos, provisioning real o administracion privilegiada no implementada.

## Documentacion y resultado

Actualizar un unico manual maestro en el repositorio privado con computador, directorio, script/comando exacto, SHA/commit, resultado, evidencia, backup y rollback, sin secretos. EDAIN 04 entrega el inventario de servicios efectivamente activos y cambios realizados. EDAIN 05 entrega PREPROD_FULL_INTERNAL_ACCEPTANCE_PASS o lista minima de defectos verificables. No usar la certificacion de pruebas internas como autorizacion automatica de exposicion externa.
