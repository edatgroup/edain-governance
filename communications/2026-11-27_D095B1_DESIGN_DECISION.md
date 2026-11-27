# EDAIN 00 — Comunicado oficial D-09.5B1 · Private Authority Link

**Fecha:** 2026-11-27

**Estado de decisión:** DESIGN BASELINE RESOLVED · CONTRACT V2 CORE DEFINED · G0 OPEN

**Estado de ejecución:** SANDBOX / NOT DEPLOYED / NO LIVE CHANGES

**Emisor:** EDAIN 00 — Control Central

**Audiencia:** EDAIN 01, 02, 03, 04 y 05

## 1. Decisión comunicada

Tras revisar el gate de D-09.5B1 y recibir las cinco evaluaciones de equipos, EDAIN 00 establece como línea base de diseño:

1. Enrollment Gateway continúa siendo la interfaz pública; Enrollment Authority es un servicio privado independiente.
2. Las interacciones de servicio a servicio requieren autenticación mutua, identidad autorizada y autorización por operación, además de validar la identidad del Contributor y la prueba de posesión del nodo.
3. Las solicitudes V2 tienen estados persistentes, idempotencia transaccional y recuperación segura; los errores siguen política fail-closed.
4. La persistencia de Enrollment se mantiene separada del procesamiento de Jobs.
5. El transporte deberá estar segregado, con mínimo privilegio y sin exposición de Authority a Internet.
6. Una aceptación de solicitud nunca equivale a aprovisionamiento, activación ni autorización de cómputo.
7. El entorno Sandbox V1 sigue separado de Enrollment V2; no hay fallback que convierta resultados de prueba en autorizaciones reales.
8. Las pruebas de EDAIN 05 IA-01..IA-20 se adoptan como base P0 de aceptación; cada PASS requerirá evidencia del entorno concreto.

## 2. Qué queda pendiente

El contrato interno V2 tiene **semántica core decidida**, pero el esquema técnico definitivo requiere conciliación de los equipos de API, Authority e Installer. También quedan pendientes decisiones operativas de infraestructura, identidad, revocación, aislamiento, recuperación y criterios de promoción.

**D-09.5B1 no autoriza** desplegar Authority, modificar VPN, firewall o ACL, emitir certificados operativos, conectar servicios reales ni activar aprovisionamiento. D-09.5B2 APPLY y cualquier CANARY requieren autorización separada de Control Central.

## 3. Acciones coordinadas por equipo

| Equipo | Próxima entrega de diseño, sin despliegue |
|---|---|
| EDAIN 01 — Dallas Web APIs | Conciliar cliente V2, DTO, mapeo de errores y contexto autenticado con EDAIN 02 |
| EDAIN 02 — Authority | Consolidar contrato, persistencia, estados, idempotencia y recuperación de resultados ambiguos |
| EDAIN 03 — Node Agent | Revisar identidad del nodo, prueba de posesión, expiración y reanudación |
| EDAIN 04 — Infrastructure | Completar inventario y propuesta privada de identidad, transporte y rollback sin ejecutar cambios |
| EDAIN 05 — Integration | Convertir IA-01..IA-20 en matriz contractual verificable y criterios de G0–G4 |
| EDAIN 00 — Control Central | Revisar las entregas, cerrar G0 y aprobar expresamente futuros gates |

## 4. Política de ejecución

- `G0` (diseño completo): **PENDIENTE**.
- `G1` (laboratorio): **NO AUTORIZADO PARA EJECUCIÓN por este comunicado**.
- `G2/G3` (validaciones de enlace y rollback): **NO AUTORIZADOS**.
- `G4` (producción por entorno): **NO AUTORIZADO**.
- Aprovisionamiento, activación de nodos y acciones mutantes: **BLOQUEADAS**.
- Consultar el último commit `main` de este repositorio antes de actuar. No asumir que esta publicación implica sincronización automática de otros repositorios.

## 5. Acuse de lectura

Cada equipo debe responder `COMMUNICATION READ PASS` o `FAIL`, indicar commit GitHub consultado, la tarea de diseño que le corresponde y cualquier discrepancia. Los documentos técnicos detallados permanecen en el repositorio **privado** de ingeniería, bajo coordinación de EDAIN 00.

**EDAIN 00 — Control Central · Comunicado informativo de diseño, no orden de despliegue.**
