# Publicar el servidor del agente en la nube

Objetivo: que Claude en Slack pueda generar piezas (plantillas y composiciones libres) sin depender de ninguna computadora. Se publica `agente/mcp-server.mjs` como servicio web y se conecta a Claude como conector MCP.

## Qué se publica

- Imagen Docker definida en `agente/Dockerfile`: Node 22, Chromium (para `generar_pieza`), Python 3 con Pillow (para `componer_pieza` y `titulo_3d`) y las tipografías.
- Expone `POST /mcp` (MCP por HTTP, sin estado) y `GET /salud` (verificación).
- Herramientas: `catalogo`, `conocimiento`, `generar_pieza`, `componer_pieza`, `titulo_3d`.

## Paso a paso (Render; Railway o Fly.io son equivalentes)

1. En render.com: **New → Web Service → Build and deploy from a Git repository** y elige el repositorio de Upper Studio (el original o tu copia).
2. **Runtime:** Docker. **Dockerfile path:** `agente/Dockerfile`. **Docker build context:** la raíz del repositorio (`.`).
3. **Plan:** mínimo 2 GB de RAM (Chromium no funciona bien con 512 MB).
4. **Variables de entorno:**
   - `AGENTE_TOKEN`: un texto largo y aleatorio (por ejemplo, 40 caracteres). Es la clave del servidor: no la compartas por canales públicos.
   - `PORT`: `8787` (Render también puede asignarlo solo).
5. **Health check path:** `/salud`.
6. Publica y espera el primer despliegue. Prueba en el navegador `https://<tu-servicio>.onrender.com/salud`: debe responder `{"ok":true}`.
7. Activa **Auto-Deploy** para que cada cambio que se sube a `main` se publique solo.

## Conectarlo a Claude (y a Claude en Slack)

1. En claude.ai: **Configuración → Conectores → Agregar conector personalizado** (en organizaciones, lo hace un administrador).
2. **URL del conector:** `https://<tu-servicio>.onrender.com/mcp/<AGENTE_TOKEN>`
   - El token va dentro de la dirección porque los conectores personalizados no siempre permiten agregar encabezados. Quien tenga la URL completa puede usar el servidor: trátala como una contraseña.
   - Si la plataforma sí permite encabezados, usa `https://<tu-servicio>.onrender.com/mcp` con `Authorization: Bearer <AGENTE_TOKEN>`.
3. Habilita el conector para Claude en Slack (o en el proyecto o espacio donde trabaja el agente) y comprueba que aparecen las 5 herramientas.
4. Prueba en Slack: *"Usa componer_pieza con el ejemplo agente/composiciones/a-producto-heroe.json y muéstrame la imagen"*.

## Mantenimiento

- **Cambiar el token:** cambia `AGENTE_TOKEN` en el servicio y actualiza la URL del conector.
- **Costo:** un plan de 2 GB en Render o Railway ronda los USD 20 a 25 al mes (revisa el precio vigente).
- **Tipografías:** la imagen incluye Noland, que es licenciada. El servidor solo devuelve imágenes, pero el repositorio público también la contiene: revisa con quien compró la licencia.

## Pendiente de verificar

El Dockerfile no se pudo construir en el entorno donde se preparó (no había Docker). Las herramientas sí se probaron por stdio y por HTTP. Si el primer despliegue falla, revisa el registro de construcción del servicio.
