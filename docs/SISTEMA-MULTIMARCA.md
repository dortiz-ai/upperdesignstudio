# Studio multimarca: cómo convertir Upper Studio en un sistema replicable

Este documento describe qué tiene que contener el sistema para que cualquier marca pueda tener su propio "Studio" (plataforma web + agente de diseño + revisión de marca) sin reescribir el código. Upper es la primera marca; el objetivo es que la segunda tarde días, no meses.

---

## 1. Principio: separar el motor de la marca

Hoy todo vive junto en `index.html` y en los scripts. Para escalar hay que dividirlo en dos capas:

| Capa | Qué es | Quién la mantiene | Cambia por marca |
|---|---|---|---|
| **Motor** | Plataforma web, generador por comando, compositor libre, revisión de marca, servidor MCP, exportación PNG/SVG/video | Equipo técnico (una sola copia) | No |
| **Paquete de marca** | Colores, tipografías, logo, recursos gráficos, plantillas, reglas, tono, conocimiento de negocio, referencias, instrucciones del agente | Equipo de marca de cada cliente | Sí |

Regla de oro: **si un dato depende de la marca, no puede estar escrito en el motor.** El motor lee el paquete de marca activo y se adapta.

---

## 2. Estructura propuesta del repositorio

```
studio/
├── motor/                         # igual para todas las marcas
│   ├── index.html                 # plataforma (lee la marca desde marcas/<id>/)
│   ├── scripts/                   # render.mjs, componer.py, titulo3d.py, exportar-*.mjs
│   ├── agente/                    # mcp-server.mjs, Dockerfile, plantilla de instrucciones
│   └── layouts/                   # composiciones genéricas (hero, banner, aviso, cards, foto…)
├── marcas/
│   ├── upper/                     # primer paquete de marca
│   │   ├── marca.json             # identidad visual (ver sección 3)
│   │   ├── fonts/                 # tipografías con su licencia
│   │   ├── assets/                # logo, ilustraciones, patrones, íconos, títulos
│   │   ├── plantillas.json        # formatos y plantillas habilitados, con su configuración
│   │   ├── reglas.json            # reglas de marca y de negocio (do / don't, severidad)
│   │   ├── voz.md                 # tono y escritura
│   │   ├── conocimiento/          # negocio por país o mercado (ec.md, co.md…)
│   │   ├── direccion-de-arte.md   # arquetipos, reglas aprobadas, revisión visual
│   │   ├── referencias/           # piezas aprobadas y no aprobadas, con nota
│   │   └── agente.md              # instrucciones específicas del agente de esta marca
│   └── _plantilla/                # paquete vacío para crear una marca nueva
└── docs/
    └── ALTA-DE-MARCA.md           # checklist de onboarding (sección 5)
```

Cada marca es una carpeta. Activar una marca = elegir `marcas/<id>/` (por variable de entorno, subdominio o selector en la plataforma).

---

## 3. `marca.json`: la identidad visual en datos

Todo lo que hoy está fijo en el código (`C`, `SCHEMES`, `LOGO_D`, `ILUS`, `FONT_DATA`, `PAL` en `componer.py`) pasa a este archivo.

```json
{
  "id": "upper",
  "nombre": "Upper",
  "mercados": { "ec": "Ecuador", "co": "Colombia" },
  "colores": {
    "primario":   { "hex": "#141D30", "nombre": "Dark Blue" },
    "acento":     { "hex": "#CDF5A3", "nombre": "Green" },
    "claro":      { "hex": "#F0FFE8", "nombre": "Cream Green" },
    "secundarios": [{ "hex": "#F1FAE2", "uso": "líneas secundarias del título 3D" }]
  },
  "combinaciones": [
    { "id": "oscuro", "fondo": "primario", "texto": "claro", "resaltado": "acento" },
    { "id": "claro",  "fondo": "claro",    "texto": "primario", "resaltado": "acento" }
  ],
  "tipografias": {
    "titular": { "archivo": "fonts/Noland-Bold.otf", "mayusculas": true, "licencia": "privada" },
    "cuerpo":  { "archivo": "fonts/RethinkSans-Variable.ttf", "pesos": [400, 500, 700, 800], "licencia": "OFL" }
  },
  "logo": {
    "vector": "assets/logo.svg",
    "versiones": { "sobre-oscuro": "acento", "sobre-claro": "primario" },
    "minimo_px": 35, "minimo_impreso_cm": 0.5,
    "opcional_en": ["banner", "aviso", "video", "foto"]
  },
  "ilustraciones": [
    { "id": "avion-letrero", "significado": "vuelos, envíos, tiempos", "claro": "...", "oscuro": "..." }
  ],
  "patrones": { "completo": "assets/patron-completo.png", "difuminado": "assets/patron-difuminado.png" },
  "cta": { "estilos": ["resaltado", "boton", "subrayado"], "por_defecto": "resaltado" },
  "permitido": {
    "degradado": "solo_con_patron",
    "sombras": "solo_planas",
    "esquinas_redondeadas": ["cta.boton", "aviso", "campana"],
    "emojis_max": 2,
    "foto_a_sangre": ["foto", "fotostory"]
  }
}
```

**Por qué en datos y no en código:** la plataforma, el compositor, el generador y la revisión leen el mismo archivo. Si la marca cambia su verde, se cambia en un lugar y todo queda coherente.

---

## 4. Qué tiene que entregar cada marca (inventario mínimo)

### Identidad (obligatorio para arrancar)
- [ ] Paleta con HEX exactos y combinaciones permitidas (qué fondo con qué texto).
- [ ] Tipografías en archivo (OTF/TTF), con **licencia que permita uso web e incrustación**.
- [ ] Logo en vector (SVG o AI), versiones por fondo y tamaño mínimo.
- [ ] Brandbook o, al menos, lista de lo permitido y lo prohibido.

### Recursos gráficos (para piezas con personalidad)
- [ ] Ilustraciones oficiales en SVG, con versión para fondo claro y oscuro, y **qué significa cada una** (cuándo usarla).
- [ ] Patrón o textura de fondo completo en alta o vector.
- [ ] Elementos sueltos: íconos, destellos, sellos, stickers, formas propias.
- [ ] Banco de fotos de producto o personas con derechos de uso.

### Voz y negocio
- [ ] Tono de voz con ejemplos de "sí" y "no".
- [ ] Conocimiento de negocio por mercado: precios, condiciones, tiempos, restricciones legales. **El agente no afirma nada que no esté aquí.**
- [ ] Palabras prohibidas o reguladas (ej.: en Upper, "pistola" o "arma").
- [ ] Límites de copy: palabras por titular, subtítulo, CTA.

### Dirección de arte
- [ ] 10 a 20 referencias aprobadas por tipo de pieza, cada una con una línea de **por qué funciona**.
- [ ] 3 a 5 ejemplos de lo que **no** se quiere.
- [ ] Formatos y canales prioritarios (redes, app, WhatsApp, impresos, video).
- [ ] Calendario de campañas y el estilo de cada una.
- [ ] Quién aprueba y qué hace que una pieza se rechace.

---

## 5. Proceso de alta de una marca nueva (onboarding)

| Paso | Qué se hace | Responsable | Tiempo estimado |
|---|---|---|---|
| 1. Kick-off | Revisar inventario (sección 4) y licencias de tipografías | Marca + técnico | 1 reunión |
| 2. Paquete base | Copiar `marcas/_plantilla/`, completar `marca.json`, subir fuentes y logo | Técnico | 1 día |
| 3. Recursos | Normalizar ilustraciones a la paleta exacta, generar versiones claro/oscuro y PNG | Técnico/diseño | 1 a 2 días |
| 4. Reglas y voz | Cargar `reglas.json`, `voz.md` y conocimiento por mercado | Marca | 1 a 2 días |
| 5. Plantillas | Elegir plantillas del motor y ajustar parámetros; crear las propias solo si hace falta | Técnico | 2 a 5 días |
| 6. Calibración | Generar 10 piezas, revisar con la marca, convertir cada corrección en regla | Marca + técnico | 1 a 2 semanas |
| 7. Agente | Publicar el servidor MCP con la marca activa y conectar el agente (Slack, etc.) | Técnico | 1 día |
| 8. Operación | Cada corrección nueva se agrega a `direccion-de-arte.md` o `reglas.json` | Marca | Continuo |

**Lo que hicimos con Upper es el paso 6**: cada corrección ("grosor parejo en el título", "categoría derecha", "precios con decimales") quedó como regla. Ese aprendizaje es el activo más valioso de cada marca.

---

## 6. Qué del motor actual ya es reutilizable y qué hay que extraer

### Reutilizable tal cual (genérico)
- Flujo de 4 pasos (Formato → Mensaje → Diseño → Descarga).
- Validación local de copy sin IA y "Reescribir con IA" con cualquier asistente.
- Elementos libres (mover, escalar, ocultar, bordes), jerarquía de texto (`*`, `^`, `~`, `|`).
- Exportación PNG, SVG editable, kit .zip, carrusel, video.
- Revisión de marca con severidades y excepciones con motivo.
- Compositor libre por capas, título 3D, revisión visual automática.
- Servidor MCP y regla de "confirmar formato antes de ejecutar".

### Hay que extraer a datos (hoy está escrito para Upper)
| Hoy en el código | Pasa a |
|---|---|
| `C`, `SCHEMES` (index.html), `PAL` (componer.py) | `marca.json → colores, combinaciones` |
| `FONT_DATA`, `fonts/` | `marca.json → tipografías` + carpeta de la marca |
| `LOGO_D`, `LB` | `marca.json → logo` |
| `ILUS`, `assets/ilustraciones/` | `marca.json → ilustraciones` con significado |
| `BRAND_RULES`, `BUSINESS_RULES` | `reglas.json` |
| `VOICE` | `voz.md` |
| `KB_DEFAULT`, `PAISES` | `conocimiento/` por mercado |
| `FORMATS`, `LIMITS`, `EL_SETS` | `plantillas.json` |
| Layouts de campaña (`L.campana`, `L.ofertas`, `L.aviso`) | `layouts/` genéricos + parámetros por marca |
| `agente/INSTRUCCIONES.md`, `PROMPT_SISTEMA.md` | Plantilla del motor + `agente.md` de la marca |

### Plantillas genéricas (motor) vs. específicas (marca)
- **Genéricas:** banner con visual, feed/historia con titular y visual, foto de fondo, cards de ofertas, aviso, carrusel, video con capa.
- **Específicas:** las que dependen de un recurso único de la marca (ej.: el título 3D de campaña de Upper). Viven en la carpeta de la marca y se registran en `plantillas.json`.

---

## 7. El agente por marca

- **Una sola plantilla de instrucciones** en el motor, con secciones que se rellenan desde el paquete: identidad, voz, reglas, formatos, arquetipos, recursos.
- **`agente.md` de la marca** solo agrega lo propio (excepciones, campañas, palabras prohibidas).
- **Un servidor MCP por marca** (o uno con la marca como parámetro), con las mismas herramientas: `catalogo`, `conocimiento`, `generar_pieza`, `componer_pieza`, `titulo_3d`.
- **Memoria por marca:** el snapshot del agente se genera desde el paquete (`exportar-buzz.mjs` → por marca).
- **Aislamiento:** el agente de una marca nunca lee el paquete de otra.

---

## 8. Gobierno y calidad

- **Versionado:** cada paquete de marca tiene su historial (git). Un cambio de regla se revisa como cualquier otro cambio.
- **Roles:** dueño de marca (aprueba reglas y excepciones), operador (crea piezas), técnico (motor).
- **Registro:** excepciones con usuario, fecha y motivo (ya existe en Upper).
- **Pruebas automáticas por marca:** al cambiar el motor, se generan 1 pieza por plantilla de cada marca y se compara con su referencia, para detectar regresiones.
- **Revisión visual obligatoria** antes de entregar (checklist de `direccion-de-arte.md`).

---

## 9. Licencias, privacidad y seguridad

- **Tipografías:** confirmar por marca que la licencia permite incrustar la fuente en una web y en un servidor. Las fuentes con licencia privada no pueden ir en un repositorio público.
- **Repositorios privados:** el motor puede ser público o privado; los paquetes de marca deben ser privados (contienen fuentes, recursos y conocimiento de negocio).
- **Fotos y referencias:** solo material con derechos de uso; las referencias de terceros se guardan como inspiración, no se publican.
- **Tokens:** un token por servidor de marca; nunca en el repositorio.

---

## 10. Modelo de despliegue

| Opción | Cómo | Para quién |
|---|---|---|
| **Una instancia por marca** | Mismo motor, una URL y un servidor MCP por marca | Agencias con pocos clientes; máximo aislamiento |
| **Multimarca con selector** | Una plataforma, la marca se elige al entrar (según usuario o subdominio) | Agencias con muchos clientes |
| **Marca blanca** | El cliente tiene su propio Studio con su dominio | Clientes que pagan por la herramienta |

Recomendación para empezar: **una instancia por marca** (es lo más simple y seguro) y migrar a multimarca cuando haya más de 4 o 5 marcas.

---

## 11. Hoja de ruta sugerida

1. **Fase 1 — Extraer Upper a paquete** (2 a 3 semanas): crear `marcas/upper/` con todo lo de la sección 6, sin cambiar el resultado visual. Prueba: las piezas de Upper salen idénticas.
2. **Fase 2 — Paquete plantilla y documentación** (1 semana): `marcas/_plantilla/` y `docs/ALTA-DE-MARCA.md`.
3. **Fase 3 — Marca piloto** (2 a 4 semanas): dar de alta una segunda marca con el proceso de la sección 5 y medir cuánto tarda.
4. **Fase 4 — Multimarca y panel** (según demanda): selector de marca, roles por marca, editor visual de `marca.json` y reglas.

---

## 12. Checklist rápido: ¿la marca está lista?

- [ ] `marca.json` completo y validado (colores, combinaciones, tipografías, logo).
- [ ] Tipografías con licencia confirmada.
- [ ] Logo vector y tamaños mínimos.
- [ ] Ilustraciones normalizadas, con significado.
- [ ] Patrón o recursos de fondo.
- [ ] Reglas de marca y de negocio cargadas, con severidad.
- [ ] Voz y conocimiento por mercado.
- [ ] Referencias aprobadas y no aprobadas, con nota.
- [ ] Plantillas habilitadas y probadas en los formatos prioritarios.
- [ ] Agente conectado y probado con 5 pedidos reales.
- [ ] Responsable de aprobación definido.
