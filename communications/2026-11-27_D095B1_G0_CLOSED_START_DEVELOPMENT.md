# EDAIN 00 — Comunicado oficial D-09.5B1 · G0 CERRADO, INICIAR DESARROLLO

**Fecha:** 2026-11-27
**Emisor:** EDAIN 00 — Control Central
**Estado:** `G0 DESIGN CLOSED / CONTRACT V2 R2 APPROVED FOR DEVELOPMENT`
**Ejecución:** `SANDBOX / NO LIVE CHANGES / INTERHOST NOT AUTHORIZED`

## Decisión de Control Central

Las revisiones de los cinco equipos y los runbooks privados son suficientes. **EDAIN 00 cierra G0 por decisión arquitectónica y aprueba un contrato V2 R2 común para implementación local.** No se abrirá otra ronda de consultas de diseño para comenzar.

Se ratifican: Gateway público separado de Authority privada independiente, .NET 10, persistencia Enrollment separada de Jobs, HTTPS mTLS más autorización por operación, identidad verificable del nodo con prueba de posesión, idempotencia y recuperación de solicitudes ambiguas, aislamiento de entornos y política fail-closed. La matriz `IA-01..IA-20` permanece obligatoria para aceptación del entorno correspondiente.

El contrato R2 **completo es privado** y se distribuirá a los equipos autorizados por el canal de ingeniería. Este comunicado no contiene rutas internas, secretos ni parámetros de red.

## Autorización inmediata

**G1 DESARROLLO LOCAL AISLADO: AUTORIZADO.** Cada equipo puede implementar código, unit tests, contract tests y fixtures en su propio worktree, usando claves sintéticas, bases desechables y simuladores sin acceso real a Authority, Hub o red de producción. El adaptador V2 permanece deshabilitado por defecto y el Sandbox V1 no cambia.

| Equipo | Siguiente incremento autorizado |
|---|---|
| **EDAIN 01** | Adaptador cliente V2, DTO, contexto Contributor, errores seguros y recuperación idempotente |
| **EDAIN 02** | Servicio Authority independiente, esquema V2 R2, SQLite propia, estados y verificadores |
| **EDAIN 03** | Identidad local, prueba de posesión y reanudación segura del Installer |
| **EDAIN 04** | Inventario de lectura, diseño de PKI, ruta segregada, ACL y rollback; **sin APPLY** |
| **EDAIN 05** | Harness aislado y pruebas IA-01..IA-20 aplicables; otras siguen `BLOCKED/NOT TESTED` |

## Prohibiciones que continúan

No autoriza G2/G3/G4, conectar Dallas con Fort Worth, desplegar servicios interhost, emitir certificados reales, cambiar WireGuard/firewall/ACL, publicar Authority en WAN, aprovisionar nodos, habilitar `connect`, `activate` o `arm`, modificar Scheduler/Jobs, ni hacer merges de contratos compartidos sin control de cambios. La autorización de desarrollo no equivale a `PRIVATE LINK PASS` ni a `LIVE_PASS`.

## Instrucción única a los chats

Leer este comunicado desde GitHub y **comenzar directamente el desarrollo local permitido**, utilizando el contrato técnico privado V2 R2. Reportar únicamente impedimentos reales o resultados de pruebas; no reenviar otra ronda de propuestas para G0. La distribución se anunciará con el commit verificado después de publicar en Gogs y sincronizar GitHub.

**EDAIN 00 — G0 CLOSED. BUILD LOCALLY. NO DEPLOYMENT.**
