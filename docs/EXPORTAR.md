# Exportar Upper Studio a otra cuenta de GitHub

Cada copia es un **repositorio independiente**: se puede ajustar a voluntad sin afectar al original ni a las demás copias. Sirve para mover el proyecto a otra cuenta o para crear el Studio de otra marca.

## Antes de exportar

- **Crea el repositorio nuevo como privado.** Incluye la tipografía Noland (licenciada) en `fonts/` y dentro de `index.html`, y el conocimiento de negocio de Upper. Si la copia es para otra marca, reemplaza ambos (ver "Adaptar la copia a otra marca").
- **No hay claves en el repositorio.** Las variables (`ANTHROPIC_API_KEY`, `STUDIO_USERS`, `AGENTE_TOKEN`) se configuran en cada servicio (Vercel, Render…), no en el código.
- El repositorio nuevo debe estar **vacío** (sin README ni licencia al crearlo).

## Opción A: importador de GitHub (sin comandos, con historial)

Funciona mientras el repositorio original sea público.
1. En la cuenta nueva: **github.com/new/import**.
2. URL del repositorio anterior: `https://github.com/<cuenta-original>/upperdesignstudio`.
3. Nombre del repositorio nuevo y **Private**. Importar.

Copia todo el historial de cambios.

## Opción B: copia limpia sin historial (recomendada para otras marcas)

Arranca con un solo commit, sin el historial de Upper. En una computadora con git:
```bash
git clone https://github.com/<cuenta-original>/upperdesignstudio.git
```
```bash
cd upperdesignstudio && bash scripts/exportar-repo.sh ../studio-nueva-marca https://github.com/<cuenta-nueva>/studio-nueva-marca.git
```
El script copia solo los archivos versionados (sin `salidas/`, `node_modules/` ni entradas del agente), crea el commit inicial y lo sube a la URL indicada.

## Opción C: copia espejo (todas las ramas e historial)

```bash
git clone --mirror https://github.com/<cuenta-original>/upperdesignstudio.git
```
```bash
cd upperdesignstudio.git && git push --mirror https://github.com/<cuenta-nueva>/<repo-nuevo>.git
```

## Plantilla para muchas copias

En el repositorio que quede como base: **Settings → General → Template repository**. Después, cada marca nueva se crea con el botón **Use this template**, como repositorio independiente.

## Después de exportar

| Qué | Dónde | Cambio |
|---|---|---|
| Plataforma en Vercel | vercel.com → New Project → importar el repo nuevo | Variables `STUDIO_USERS` y, si se usa, `ANTHROPIC_API_KEY` |
| Servidor del agente | `agente/PUBLICAR.md` | Elegir el repo nuevo y crear un `AGENTE_TOKEN` nuevo |
| Artifact de claude.ai | `CLAUDE.md` (sección Técnica) | Publicar uno nuevo desde la cuenta nueva y actualizar la URL |
| Agente (Slack u otro) | Instrucciones del agente | Apuntar a la URL del repo nuevo para `git pull` |
| Referencias al original | `CLAUDE.md`, `agente/README.md` | Cambiar URLs y nombres de cuenta |

## Adaptar la copia a otra marca

Mientras no se haga la separación motor/marca (`docs/SISTEMA-MULTIMARCA.md`), la marca está escrita en estos lugares:
- **Colores:** `C` y `SCHEMES` en `index.html`; `PAL` en `scripts/componer.py`; `COLORS` en `scripts/titulo3d.py`.
- **Tipografías:** `fonts/` y `FONT_DATA` en `index.html` (regenerar el base64 desde `fonts/`).
- **Logo:** `LOGO_D` y `LB` en `index.html`; `assets/png/logo/`.
- **Ilustraciones:** `assets/ilustraciones/`, `assets/png/ilustraciones/` y `ILUS` en `index.html` y `scripts/componer.py`.
- **Patrones y recursos:** `assets/campana/`, `assets/avisos/`, `assets/titulos/`.
- **Reglas, tono y conocimiento:** `BRAND_RULES`, `BUSINESS_RULES`, `VOICE`, `KB_DEFAULT` y `PAISES` en `index.html`.
- **Agente:** `agente/INSTRUCCIONES.md`, `agente/PROMPT_SISTEMA.md`, `agente/conocimiento/` (luego `node scripts/exportar-agente.mjs`).
- **Referencias:** `docs/referencias/`.
- **Guía del proyecto:** `CLAUDE.md`.
