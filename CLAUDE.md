# Upper Studio — contexto para Claude

Workflow web para que el equipo de Upper (courier internacional, Ecuador) produzca piezas gráficas fieles al Brandbook 2025, con copy validado por Claude y revisión de marca automática. Se publica en claude.ai como artifact y en hosting propio con `server.js`.

Antes de cambiar algo, lee esta guía completa. Las decisiones de abajo las tomó el equipo de marca: no las reviertas sin que lo pidan.

## Flujo (orden fijo, 4 pasos)
No hay paso de Requerimiento: el equipo lo eliminó porque no incidía en la ejecución y no hay base de datos de requerimientos. Internamente los pasos conservan los ids 2 a 5 (`VIEWS`), pero se muestran como 1 a 4.
1. **Formato:** selector de **país** (Ecuador o Colombia; define conocimiento de marca, Do's y Don'ts y textos de los mockups), formato y una de sus 3 composiciones. Cada una muestra un **mockup de ejemplo** (siempre con la composición original: `renderSample` ignora la disposición, los textos adicionales y los archivos del ejecutor; mensaje de muestra `SAMPLE`, en su contexto: app, feed, chat, historia, mostrador o vitrina) y, opcionalmente, su **esquema neutro**. El mockup de Banner in-app recrea la pantalla de inicio real de la app (`drawAppHome`, referencia en `docs/referencias/app-inicio-ecuador.png`) y cambia textos y casilleros según el país. El diseño con el copy del ejecutor solo se ve en el paso 4.
2. **Mensaje:** el ejecutor escribe su propuesta. **"Validar con lineamientos de marca"** corre sin IA ni conexión (`localVerdict`): aplica las reglas de texto y de negocio del país y responde Aprobado o Rehacer, con lo que hay que corregir y lo que pide criterio ("Revísalo tú": tono, etc.). **"Reescribir con IA"** no llama a ninguna API: arma un prompt (`rewPrompt`) con `VOICE`, `knowledgeBlock()`, los Do's y Don'ts del país, la propuesta, el copy actual y las fallas encontradas; lo copia y abre la IA que elija el ejecutor (Claude, ChatGPT, Gemini, Copilot u otra). El ejecutor pega la respuesta (formato VERSIÓN / TITULAR / CTA…), `parseAiResp` llena los 5 campos ("Completado con IA"), deja las otras versiones como alternativas y vuelve a validar.
3. **Diseño**, en este orden: propuesta inicial (vista previa grande) → Visual de la pieza → "¿Qué más necesita la pieza?" (pedido abierto: "Interpretar con IA" copia un prompt corto con `knowledgeBlock()` y las reglas de marca, abre la IA del ejecutor y `parseInterp` aplica la respuesta pegada con las líneas QR/FECHA/CODIGO/…/ACEPTADO/RECHAZADO/FALTA; sin API) → Elementos adicionales (textos libres, QR y aliados) → Revisión de marca.
   - Visuales: 6 ilustraciones, foto de producto, **Productos recortados** (1 a 4 PNG sin fondo, grandes y algo girados; `drawRecortes`), **Cards de producto** (hasta 3, tipo tienda: foto, precio en Noland, precio anterior tachado y nombre, todo opcional; con solo foto, la foto ocupa la card completa; esquinas rectas; `drawCards`) y solo cinta. Recortes y cards van sueltos sobre la cinta verde en arco (`tabCard`), no sobre la tarjeta. El pedido libre puede elegir estos visuales y completar nombre y precios de las cards solo con datos que el ejecutor dé (campo `productos`).
4. **Descarga:** las dos combinaciones de color, PNG y **SVG editable** por pieza, y kit .zip de 12 formatos (PNG + SVG) con `revision.txt`.

## Banner in-app (referencias en `docs/referencias/banners/`)
- La plantilla `hero` de in-app (1059×465, nombre "Banner") usa la composición `L.banner`, hecha a partir de los banners de referencia del equipo: fondo con patrón (`patron`), texto a la izquierda centrado en vertical (antetítulo en Rethink 500 como frase, titular Noland, CTA justo debajo; `textH` mide antes de dibujar) y visual a la derecha: ilustración en tarjeta redondeada con borde verde, PNG recortados grandes saliendo por el borde con arco verde (`cinta`), foto de producto o cards.
- **Logo oculto por defecto** en el banner (pedido del equipo, como en las referencias: vive dentro de la app). `EL_HIDE_DEF` define elementos ocultos por defecto; `elHidden` lo respeta y el panel permite mostrarlo.
- Las demás plantillas que usan `L.hero` (historias, A5, etc.) no cambian.
- Conocimiento: secciones `ec_banners` y `co_banners`; los posts de referencia (`docs/referencias/social/post-*.webp`) se describen en `ec_disenos` y `co_disenos`. El agente (`agente/PROMPT_SISTEMA.md`, `INSTRUCCIONES.md`, `conocimiento/marca.md`) prioriza PNG recortados y composiciones sobre las ilustraciones cuando hay recursos.

## Aviso importante (feriados y avisos; referencias en `docs/referencias/avisos/`)
- Plantilla `aviso` (Redes sociales, 1080×1920, `L.aviso`, fuera del kit con `nokit`): patrón completo (`assets/avisos/patron-completo-9x16.png`, máscara alfa sacada de la plantilla del equipo), tarjeta translúcida redondeada, ícono (`assets/avisos/icono-aviso.png`), etiqueta verde redondeada con el titular y el mensaje centrado (`avisoText`: `*palabra*` en negrita, Rethink Sans). Sin logo por defecto (`EL_HIDE_DEF`).
- **Etiqueta y tarjeta redondeadas: excepción aprobada por el equipo solo para este formato.** En el aviso el subtítulo admite 200 caracteres y 40 palabras, y el total 45 palabras.
- No sirve para carrusel (al activar carrusel pasa a feed).

## Carrusel (solo Redes sociales)
- En Formato, "Tipo: Post | Carrusel" y número de láminas (2 a 10, `CAR_MIN`/`CAR_MAX`). Todas comparten formato, plantilla (no historias) y combinación de color.
- Estado en `S.car` (`on`, `n`, `idx`, `slides`). La lámina activa vive en `S.copy` y `S.extras` (visual, productos, foto), así render y reglas no cambian; `selectSlide`, `withSlide(i, fn)` y `slideTpl(i)` (con `__slide`, que entienden `reviewOf` y `pieceName`) manejan las demás.
- Mensaje: chips de lámina con estado (cumple / por corregir). "Reescribir con IA" pide el carrusel completo (LÁMINA 1…n: portada con gancho, una idea por lámina, CTA solo en la última) y `parseSlides` lo reparte. Las láminas intermedias pueden ir solo con subtítulo.
- Diseño: tira swipe de miniaturas livianas (`drawSwipe`, ~200 px; solo se redibuja la activa al editar) sobre la vista previa grande.
- Descarga: tira swipe por combinación y "Descargar carrusel .zip" (`exportCarousel`): carpetas `png/` y `svg/` numeradas 01…n, `revision.txt` y `mensaje.txt`. No hay kit multiformato en carrusel.

## Video (formato "Video": `vfeed` 4:5 y `vsq` 1:1)
- El ejecutor sube un video madre (MP4/MOV) en Diseño; `L.video` lo dibuja a sangre (`coverMedia`) y encima una capa gráfica estática: pestaña con logo, titular en Noland sobre bloque azul recto (`blockText`, `*` en verde), card de producto con borde verde (`vidCard`, usa `S.extras.productos[0]` y el destacado como resaltado); si el producto no tiene nombre ni precios, la foto se muestra completa con su proporción y solo el borde verde (fotos que ya traen la información), CTA y subtítulo como barra de mensaje. Bloques siempre rectos; sin sombras. No muestra fecha, código ni QR (avisa).
- Vista previa: cuadro elegido con el deslizador y "Reproducir vista previa" (sin sonido). La capa se renderiza una vez (`opt.__overlay`) y se compone sobre cada cuadro.
- Exportación en el navegador (`exportVideo`): canvas + `MediaRecorder` en tiempo real, con el audio del video por Web Audio (opción "Exportar sin audio"). MP4 y MOV en H.264 donde el navegador lo soporte (Chrome, Edge, Safari); si no, WebM con aviso. El MOV es el mismo H.264 con extensión .mov; sin AAC sale sin audio. También "Capa gráfica PNG" transparente para editores de video. Los videos no entran al kit multiformato (`kitTpls`) ni a carruseles; no hay SVG de video.

## Elementos libres (todos los formatos)
- Elementos por composición (`EL_SETS`). Banner, Pestaña, Cupón y Foto de fondo: **cada bloque de texto es independiente** (antetítulo, titular, subtítulo, destacado, CTA, código, fecha y legal), más logo, visual, **tarjeta del visual** (o del cupón) y cinta verde. Los textos se envuelven solos: `text()`, `eyebrow()`, `ctaText()`, `offer()` y `tag()` llaman a `autoEl` según su etiqueta (`TXT_EL`, `AUTO_EL`). Video: logo, antetítulo y titular, card de producto, CTA y mensaje. El panel solo lista los elementos que la pieza tiene.
- `measureEls` dibuja la composición una vez en un contexto de medición (`trackCtx`) para obtener el contorno de cada grupo; con eso se aplica mover (`dx`, `dy` en fracciones del lienzo) y tamaño (`s`, escala desde el centro, 40 % a 220 %). Se mide solo cuando hace falta (`layHas`) y siempre en la vista previa de Diseño.
- Cada visual muestra solo su propio campo de carga (`fotoProdField` solo en "Foto de producto"; la lista de productos en recortes y cards), así subir un archivo no cambia el visual elegido.
- Sin la tarjeta del visual, la ilustración y las cards usan el color del fondo de la pieza (versión de ilustración correcta para el contraste).
- Quitar desde la vista previa: con un elemento seleccionado, la × del recuadro o la tecla Supr (`delSel`). Un producto recortado se elimina de la lista; los demás elementos se ocultan y vuelven desde el panel o con "Restablecer diseño". El logo solo se quita donde es opcional.
- Un grupo oculto oculta también lo que tiene dentro (por ejemplo, los productos dentro de "Visual") y esos elementos no se pueden seleccionar (`EL_HID`). Elegir un visual o subir productos o una foto vuelve a mostrar el visual (`showVisual`).
- En Diseño: arrastrar un elemento lo mueve; al tocarlo aparece un recuadro con una esquina para cambiar el tamaño. Panel "Elementos": tamaño, visibilidad y borde (sin borde, fino, grueso, doble o punteado; verde, crema o azul; siempre recto, `elStroke`). "Restablecer diseño" limpia la composición actual. El tamaño se ajusta solo en la vista previa (el panel no tiene deslizadores).
- La configuración se guarda por composición (`lay.pos/sty/hide` con claves `layout.elemento`) y en el borrador del navegador; aplica al PNG, al SVG, al kit y al video.
- **Logo:** opcional solo en Video y Foto de fondo (`EL_LOGO_OPT`; la regla pasa con "Logo oculto a propósito"). En las demás se puede mover y redimensionar, pero no ocultar, y la regla de tamaño mínimo mide el logo ya escalado.
- `SvgCtx` soporta `setLineDash` (punteado en el SVG).
- **Productos recortados libres:** cada producto es un elemento propio (`p0`…`p3`): se arrastra y redimensiona en la vista previa (gana el elemento más pequeño bajo el cursor), se reordena con ↑/↓ y tiene giro, tamaño y **silueta** (`silImg`: contorno, línea separada o sombra plana, en verde, crema o azul; se genera desde la transparencia del PNG y se guarda en caché). La sombra es plana, sin desenfoque, para no romper la regla de "sin sombras".

## Copy
- Campos del Mensaje: antetítulo, titular, subtítulo, destacado y llamado a la acción. **Empiezan vacíos.** La propuesta escrita no se guarda en el borrador del navegador.
- **Elementos adicionales** (paso Diseño, panel 3), todos opcionales y vacíos por defecto:
  - **Hasta 3 textos adicionales** (`S.extras.textos`, elementos `x0`–`x2`, `drawExtras`). Cada uno tiene tipografía (Rethink Sans o Noland, que va siempre en mayúsculas), caso (como se escribió, MAYÚSCULAS o minúsculas), color (automático o de la paleta), bloque recto (sin bloque, azul, verde o crema) y borde. Arrancan en una fila al pie de la pieza y se mueven, redimensionan y quitan en la vista previa.
  - **QR** y **logos de aliados** (máx. 3).
  - Reemplazan a los antiguos campos nota, fecha, código y legal: `migrateExtras` pasa esos valores de borradores viejos a textos adicionales, y "Interpretar con IA" devuelve líneas `TEXTO:`.
  - El **mensaje de WhatsApp o push** se escribe en el paso Mensaje (desplegable al final).
  - Nunca se llenan solos; solo el ejecutor o la IA a pedido explícito, marcando "Completado con IA".
- El pedido abierto del paso 4 no toca los campos del Mensaje.
- **Jerarquía dentro de un texto** (titular, subtítulo y todo lo que pasa por `text()`): `*resaltado*`, `^más grande^` (×1,6), `~más pequeño~` (×0,62) y `|` para salto de línea. Los botones cambian solo las letras seleccionadas: `richApply` lee las marcas como atributos por letra y vuelve a escribirlas limpias. Barra de botones (Resaltar, A+, A−, Salto) en Mensaje y en Diseño ("Editar textos aquí"), `fmtBar`/`bindFmt`. Las líneas toman la altura de su palabra más grande y las palabras se alinean por la base. Contadores, reglas y nombres de archivo ignoran las marcas.
- Tono: skill Upper UX Writer, embebido en la constante `VOICE` de `index.html`. La app no depende del skill instalado.

## Marca
- Colores: solo Upper Dark Blue `#141D30`, Green `#CDF5A3` y Cream Green `#F0FFE8`. Combinaciones: verde + azul oscuro, y azul oscuro + claro Upper.
- Tipografías: Noland Bold (titulares, siempre en mayúsculas) y **Rethink Sans** (cuerpo, decisión del equipo en lugar de Tropiline Sans). Van **incrustadas en `index.html`** (`FONT_DATA`, base64 de `fonts/Noland-Bold.otf` y `fonts/RethinkSans-Variable.ttf`): la página funciona en cualquier web sin la carpeta `fonts/`, no hay tipografías de reemplazo ni se pueden cambiar desde la interfaz. Si no cargan, `gate()` bloquea toda descarga (regla `d_type`, garantizada por la plataforma). Si cambia una versión, regenera `FONT_DATA` desde `fonts/`. Noland es licenciada: el repositorio debe seguir privado y la página solo en webs internas de Upper.
- Logo: vector oficial embebido (`LOGO_D`), color según el fondo, mínimo 35 px en pantalla / 0,5 cm impreso.
- Ilustraciones: solo las 6 oficiales de `assets/ilustraciones/`, versión `_claro` u `_oscuro` según el fondo. Colores normalizados a la paleta exacta. Original en `fuentes/NUEVAS_ILUSTRACIONES.ai`.
- **CTA con tres estilos** (decisión del equipo, `S.extras.ctaEstilo`, selector en el panel Elementos, `cta_estilo` en el generador): `resaltado` (por defecto: fondo verde recto como `*`), `boton` (botón verde redondeado, como en las referencias) y `subrayado` (texto con línea debajo). Fuera del CTA, sin bloques redondeados con texto (regla `n_stroke`). No se agregan elementos que no estén en el copy (nada de flechas). Antetítulo, destacado, fecha y código también van como texto, sin cajas ni contornos. El recuadro del QR es de esquinas rectas.
- **Emojis en la gráfica: permitidos con moderación** (decisión del equipo). La regla `n_emoji` pasó a recomendación y avisa con más de 2 emojis por pieza. Botón 😊 en la barra de formato (`EMOJIS`); las fuentes caen a la tipografía de emojis del sistema para esos caracteres, así que se ven distinto según el dispositivo que exporta. Los prompts de IA permiten hasta 2.
- Sin sombras ni fondos fotográficos completos. **Degradado:** solo suave y en el fondo con el patrón ilustrado (`bgGrad`, opción "Fondo con degradado" en Elementos, `degradado: true` en el generador; banner, campaña y ofertas). `SvgCtx` exporta degradados lineales. **Excepción pedida por el equipo:** la composición **Foto de fondo** (`L.foto`, plantillas `foto` 4:5 y `fotostory` 9:16 en Redes sociales), con foto a sangre y texto de marca abajo, centrado: antetítulo en Rethink Sans espaciado, titular en Noland con el resaltado recto de `*`, destacado, subtítulo y CTA. El logo va en una pestaña verde sólida, nunca sobre la foto (regla `n_logo_bg`). Sin sombras ni degradados para legibilidad: `photoLum` avisa si la foto es clara donde va el texto; encuadre arriba/centro/abajo (`fondoY`). No muestra código ni QR. La foto es por lámina en carrusel. Referencias en `docs/referencias/social/foto-*.webp`.

## Campaña (componentes del editable de Black Friday)
- **No es una plantilla fija** (pedido del equipo): las plantillas `campana` y `campanastory` tienen `hidden: true`, no aparecen en Formato ni en el kit, y la pieza "El verdadero Cyber Day" se abre sola en Diseño (`loadCyberDay`, una vez por navegador con la marca `upper_cyberday_v2`). Si la pieza activa es una plantilla oculta, la plataforma abre en Diseño y recarga las personas del ejemplo.
- Composición `L.campana` con los componentes de `Post y Story - Black Friday.ai` (no está en el repo por su tamaño; referencias en `docs/referencias/campana/`): patrón difuminado como máscara alfa teñida (`assets/campana/patron-*.png`), destellos e ícono de TikTok como trazados (`normPath`), título 3D (`extrude`, −3,5°) con **líneas del mismo ancho** (`fitLines` en `text()`), recuadro de información (destacado | CTA + ícono), personas recortadas y recuadro de mensaje (`twoLines`). Recuadros redondeados con borde: excepción aprobada para esta campaña. En esta composición el destacado y el CTA admiten hasta 24 caracteres.
- **Ofertas (historia de cards, estilo "Ofertas por el 11.11")**: composición `L.ofertas`, plantilla oculta `ofertasstory` (1080×1920). Patrón difuminado, destello, antetítulo espaciado, titular en Noland verde (una línea), subtítulo con marcas y hasta 4 cards 2×2 (`offerCard`: parte clara con la foto, etiqueta de descuento, sello con destello `campStar`, nombre, divisor y precio). Las cards redondeadas son la misma excepción aprobada de campaña. Las fotos con fondo blanco se recortan solas (`knockWhite`, relleno desde los bordes). Campo de producto `desc` (descuento; `descuento` en el generador). Zona baja libre para el sticker de enlace; CTA opcional. Se abre una vez por navegador (`loadOfertas`, marca `upper_ofertas_v1`) con el ejemplo "Ofertas por Black Friday 🇺🇸" y productos ordenados por descuento. En Diseño, "Piezas de campaña" (`campPicker`) cambia entre Cyber Day y Ofertas.
- Copy de la pieza: titular `El verdadero|*Cyber Day*|está en 🇺🇸`, destacado `27/11|9:00 PM`, CTA `Live en` con ícono de TikTok y subtítulo "Tendremos sorteos para aprovechar la temporada de ofertas". Todo se edita en Diseño ("Editar textos aquí").

## Conocimiento de marca por país
- Panel "Conocimiento de marca" con dos pestañas: Ecuador y Colombia. Base inicial en `KB_DEFAULT` (`index.html`), tomada de upper.com.ec/ayudaecuador y upperlogistics.com/es/ayuda; copia de referencia en `docs/conocimiento/`.
- El país elegido en Formato decide qué conocimiento y qué reglas aplica Claude: `knowledgeBlock()` se agrega a los prompts de validar mensaje, revisar tono e interpretar pedidos. Claude no debe afirmar datos que no estén ahí.
- Diferencias clave: Ecuador tiene bodegas en Miami y Madrid, tarifas con "+ IVA", tasa de USD 20 por orden (la cobra el gobierno), 4x4 y retiro en 4 agencias (domicilio cuesta USD 3,50 + IVA). Colombia solo tiene bodega en Miami (Doral), USD 5 por libra con entrega a la puerta incluida e impuestos desde USD 200.
- Tiempos de Ecuador: el dato operativo es de 7 a 10 días hábiles desde Miami (confirmado por el equipo). "En 7 días" se mantiene como claim de marketing aprobado para Ecuador; en Colombia solo se usan los tiempos publicados.
- Sección "Formatos de diseño para redes" (`ec_disenos`, `co_disenos`): patrones de las piezas de referencia en `docs/referencias/social/`; Claude la usa al interpretar pedidos de diseño. Lo que choca con la revisión de marca (emojis, cápsulas redondeadas, degradados) no se replica. Si el conocimiento ya fue editado, `kbOf` suma al final las secciones nuevas de `KB_DEFAULT`.
- Lo editado se guarda compartido: `config/conocimiento` en el artifact y `conocimiento.json` en `DATA_DIR`. Los cambios quedan en el historial.

## Revisión de marca
- Catálogo en `BRAND_RULES` y reglas de negocio por país en `BUSINESS_RULES` (`index.html`); cada regla tiene `pais` (`all`, `ec` o `co`) y solo aplica a campañas de ese país. Las de negocio se editan igual que las del brandbook (opción B).
- Catálogo de marca en `BRAND_RULES`. Cada regla tiene tipo (Do / Don't), verificación (automática, Claude, ejecutor o garantizada por la plataforma) y severidad (Bloqueante, Alerta, Recomendación).
- Reglas de negocio con verificación automática por patrones de texto (sin IA): tarifas con + IVA, domicilio gratis, "sin impuestos" sin condición, origen España o agencias en Colombia, tiempos no publicados, productos restringidos y jerga logística.
- Reglas del equipo de marca: titular ≤ 7 palabras, subtítulo ≤ 15 palabras, un solo CTA, sin botones ni bloques redondeados, no sobreinformar (≤ 30 palabras sin fecha, código ni legal) y el tono del skill.
- Edición (opción B): las reglas del brandbook no se borran; se pueden suavizar o desactivar **con motivo obligatorio**. Las del equipo se agregan, editan y borran libremente. Todo queda en el historial.
- Al descargar con incumplimientos aparece un aviso: Alerta deja continuar; Bloqueante exige un motivo. Cada excepción se registra con usuario, fecha y motivo.
- Almacenamiento compartido: en claude.ai, la base `db` del artifact (`config/reglas`, `cambios`, `excepciones`); en hosting propio, `DATA_DIR` (`reglas.json`, `cambios.jsonl`, `excepciones.jsonl`).

## Exportación SVG editable
- `SvgCtx` imita el contexto 2D del canvas y escribe SVG; `renderSvg()` corre las mismas composiciones (`L.*`) que el PNG, así ambos salen idénticos.
- Textos editables: una línea = un `<text>`, palabras resaltadas como `<tspan>`; fuentes "Noland" (700) y "Rethink Sans". Logo como `<path>` (`LOGO_D`), ilustraciones como SVG anidado (texto guardado en `img.__svg` al cargarlas), fotos y QR como imagen incrustada.
- No se genera .AI (formato propietario): el SVG se abre en Illustrator y se guarda como .AI.
- Si una plantilla nueva usa otra función del canvas, agrégala a `SvgCtx` y compara PNG vs SVG de las 12 piezas.

## Técnica
- `index.html`: app completa y autocontenida, escrita como fragmento (sin `<html>`/`<head>`), formato que exige el artifact de claude.ai. `server.js` le agrega el esqueleto al servirla.
- El artifact publicado vive en https://claude.ai/artifact/PVXfvYdm6SMJGQyHL5gZqo. Capacidades: `sample`, `downloads`, `db`, `user` (perfil).
- Vercel (`upperdesignstudio.vercel.app`): `npm run build` (`scripts/build.mjs`) genera `public/` con la página envuelta por `lib/pagina.js`; `server.js` queda como función solo para `/api`; `proxy.js` (Routing Middleware) pide usuario y contraseña con `STUDIO_USERS`. Sin almacenamiento externo, en Vercel los endpoints de reglas y conocimiento responden 404 y la app usa el navegador. No sirvas archivos estáticos desde `server.js` en Vercel: no se incluyen en la función.
- `server.js`: Node 20+, SDK `@anthropic-ai/sdk`, modelo por defecto `claude-opus-5-5`. Usuarios en `STUDIO_USERS="nombre:clave,…"`. La API key nunca llega al navegador.
- Plantillas: 3 composiciones adaptables (`L.hero`, `L.tab`, `L.cupon`; el banner in-app usa `L.banner`) × 4 formatos = 12 piezas, más Foto de fondo (`L.foto`) en Redes sociales: 14 en el kit (Campaña está oculta). Las medidas se calculan en proporción al lienzo.
- Verificación visual: prueba solo la pieza afectada (no renderices las 12 plantillas salvo que se pida): el equipo pidió ahorrar tokens.

## Agente de Slack y generador por comando
- **Si la sesión viene de Slack o te piden una pieza por chat, sigue `agente/INSTRUCCIONES.md`**: preguntar una sola vez lo que falte (con opciones por defecto), adaptar referencias a Upper, generar, revisar y entregar.
- **Dirección de arte** (`agente/conocimiento/direccion-de-arte.md`): requerimiento que el agente comparte cuando piden nuevas propuestas (3 direcciones: segura, de campaña y exploratoria), reglas aprobadas por el equipo (título 3D, cards de ofertas, categoría derecha, patrón difuminado, precios con decimales), revisión visual antes de entregar y lo que el equipo aún debe entregar. Cada corrección nueva del equipo se agrega ahí.
- **Título 3D** (`scripts/titulo3d.py`, solo Pillow): mismo contorno y relieve en todas las líneas, separación como `docs/referencias/titulos/`, bandera 3D en `assets/titulos/bandera-usa-3d.png`.
- **Regla obligatoria del agente:** si el pedido no especifica formato y tamaño, se pregunta y no se ejecuta hasta tener la respuesta (no hay formato por defecto y el "dale" no lo cubre).
- `scripts/render.mjs`: genera PNG + SVG + `revision.json` desde un `pedido.json` (ejemplo en `agente/pedido-ejemplo.json`) abriendo la misma `index.html` en Chromium sin pantalla (Playwright). `--catalogo` lista formatos, plantillas, visuales y elementos; `--conocimiento ec|co` imprime tono, conocimiento y reglas. Admite disposición libre, jerarquía de texto, productos con silueta, foto de fondo y carruseles. No exporta video.
- `datos/equipo.json`: conocimiento y reglas editados en la plataforma (botón "Exportar para el agente" en Conocimiento de marca). Súbelo al repo para que el agente use lo mismo que el equipo.
- `window.__studioReady` indica que la página terminó de cargar (tipografías e ilustraciones); el generador lo espera.
- `salidas/` y `agente/entradas/` están en `.gitignore`.
- **Paquete de agente para otras plataformas** (`agente/README.md`):
  - `PROMPT_SISTEMA.md`: instrucciones autosuficientes del agente.
  - `conocimiento/`: `ecuador.md`, `colombia.md`, `catalogo.json` y un pedido de ejemplo, generados con `node scripts/exportar-agente.mjs`. Hay que regenerarlos al cambiar el conocimiento o las reglas.
  - `mcp-server.mjs`: servidor MCP con las herramientas `catalogo`, `conocimiento` y `generar_pieza`, por stdio o con `--http PUERTO`. En HTTP, el token va en `AGENTE_TOKEN`.
  - `Dockerfile`: para publicar el servidor MCP en modo HTTP.

## Pendientes conocidos
- ¿Suavizar una regla del brandbook debe requerir aprobación de un rol de marca?
- Severidades por defecto y el límite de 30 palabras están por validar con el equipo.
- Imprenta: marcas de corte, PDF y zona de sangrado visible.
- Formatos por sumar: header de newsletter, banners de anuncios de la app y piezas animadas.
- La composición "Welcome to the Upper Club" (páginas 3 y 4 del .ai) no se usa todavía.
