# GOV-002 — Repositorio público de gobernanza en Gogs

**Decisión de diseño:** 2026-11-26 · **Responsable:** EDAIN 00.

## Objetivo

Permitir que EDAIN 01–05 consulten bajo demanda decisiones y reglas comunes sin copiar manualmente cada documento a todas las conversaciones. El repositorio de código e infraestructura continúa **privado**.

## Política

- Repositorio público de documentación: `rperez/edain-governance`.
- Rama de publicación: `main`.
- Clonación, navegación y lectura: anónimas, una vez validada la configuración pública.
- Escritura: autenticada y limitada a cuentas autorizadas por Gogs. Preferir token personal a la contraseña principal; no incrustar credenciales en URLs.
- EDAIN 00 autoriza la incorporación de decisiones compartidas.
- Ningún documento público debe contener secretos, datos personales, IP internas, endpoints administrativos, procedimientos sensibles, logs de producción o credenciales.
- No publicar una copia de la carpeta `.git`, ni clonar con historial del repositorio privado y hacer push a este repositorio.

## Verificaciones para cerrar GOV-002.1

1. Confirmar que el repositorio se creó vacío y separado del repositorio privado.
2. Revisar manualmente el contenido de los documentos públicos.
3. Realizar el primer commit con historial nuevo, sin importar commits privados.
4. Publicar con autenticación a `main` y comprobar SHA local/remoto.
5. Probar `git ls-remote` y lectura/clonación anónimos, sin helper de credenciales.
6. Confirmar que un usuario no autorizado no puede escribir, sin intentar operaciones disruptivas.

La creación del repositorio y la aprobación de GOV-002 **no equivalen** a haber completado todas estas verificaciones.

## Uso desde los chats

Antes de comenzar un trabajo, consultar [GOVERNANCE_INDEX.md](../GOVERNANCE_INDEX.md) en la rama `main`, identificar SHA y leer decisiones pertinentes. El acceso es **bajo demanda**; no existe sincronización automática permanente entre conversaciones de ChatGPT.
