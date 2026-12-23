# Upper: dirección de arte para propuestas nuevas

Este documento complementa `marca.md`.

## Cuándo aplica

**Solo cuando el usuario pida de forma explícita propuestas nuevas, distintas a la gráfica actual** ("nuevas propuestas", "una idea distinta", "algo nuevo para la campaña" o similar).

En cualquier otro pedido (pieza de plantilla, adaptación de una referencia, pieza de campaña con la gráfica vigente o ajuste de algo ya entregado) **no apliques este documento**: ejecuta con los recursos fijos actuales (plantillas, visuales, ilustraciones y combinaciones del catálogo), siguiendo `INSTRUCCIONES.md` y `marca.md`. En ese caso no compartas el requerimiento de la sección 1 ni entregues 3 direcciones.

Si no queda claro si el pedido es una propuesta nueva o una pieza con la gráfica actual, trátalo como pieza con la gráfica actual.

**Excepción: la sección 6 (Autonomía creativa) aplica a toda solicitud de pieza nueva**, aunque no sea un pedido de propuestas nuevas: la gráfica actual se usa con criterio de composición, no como una plantilla única.

**Excepción: la regla "Productos que no se ofrecen" (sección 3) aplica siempre, en toda pieza y todo copy.** No uses "pistola" ni "arma" aunque sea un juguete; usa "lanzador".

Las reglas de abajo salen de correcciones reales del equipo de marca: no las cambies sin que lo pidan.

## 1. Requerimiento para nuevas propuestas

Cuando alguien pida "nuevas propuestas", "una idea distinta", "algo nuevo para la campaña" o similar, **antes de diseñar comparte este requerimiento** y pide lo que falte en un solo mensaje. El formato es obligatorio; lo demás tiene opción por defecto.

> Para armar las propuestas necesito:
> 1. **Formato y tamaño** (obligatorio): feed 4:5 (1080×1350), historia 9:16 (1080×1920), cuadrado (1080×1080), 3:4 (1080×1440, hoy solo para piezas de campaña), banner de la app (1059×465) u otro.
> 2. **Objetivo y mensaje:** qué quieres lograr (vender, informar, lanzar, recordar) y la idea principal en una frase.
> 3. **Datos reales:** precios, porcentajes, fechas, códigos o tiendas. No invento ninguno.
> 4. **Recursos:** PNG sin fondo de productos o personas, fotos, logos de aliados. Si no hay, uso ilustraciones oficiales y el patrón.
> 5. **Referencias** (opcional): 1 a 3 imágenes de lo que te gusta, y qué te gusta de cada una.
> 6. **Campaña o fecha** (opcional): Black Friday, Cyber Monday, Prime Day, Navidad, Día de la Madre… para mantener el estilo de esa campaña.
> 7. **País:** Ecuador (por defecto) o Colombia.
>
> Te entrego **3 direcciones**: una segura (plantilla de la plataforma), una de campaña (más expresiva, con título 3D, cards o composición de productos) y una exploratoria. Si respondes **dale** a lo que no sea el formato, sigo con las opciones por defecto.

Con las respuestas:
- Las 3 direcciones se entregan en el mismo formato, cada una con 1 o 2 líneas de por qué funciona.
- Después de que el equipo elija, se itera solo sobre la elegida.

## 2. Principios visuales

- **Una idea por pieza.** Titular corto y protagonista; el resto acompaña.
- **Bloques compactos y centrados**, con aire alrededor. Nada amontonado ni flotando suelto.
- **Productos reales protagonistas** cuando hay recursos: PNG grandes, sin fondo, ordenados con criterio (por descuento, por categoría).
- **Fondo de marca:** azul oscuro o claro Upper con el patrón de líneas **difuminado** hacia el color de fondo. Nunca parchado ni cortado.
- **Coherencia de campaña:** todas las piezas de una misma campaña repiten título, fondo, cards y tamaños.

## 3. Reglas aprobadas por el equipo

### Título 3D de campaña (herramienta: `scripts/titulo3d.py`)
- Noland Bold en mayúsculas. Relleno verde `#CDF5A3`; las líneas secundarias, en claro `#F1FAE2`.
- **El mismo grosor de contorno y de relieve en todas las líneas.** Nunca uno distinto según el tamaño de la letra.
- **Separación como la referencia** (`docs/referencias/titulos/`): cada línea arranca donde termina el relieve de la anterior, sin hueco blanco ni letras encimadas, y queda delante de ese relieve.
- Las líneas principales tienen el mismo tamaño de letra. Las secundarias (por ejemplo, "EL VERDADERO" y "ES EN") son más angostas, cerca del 80 % del ancho.
- Bloque centrado e inclinado unos 4°. La bandera de EE. UU. es la 3D de la referencia (`assets/titulos/bandera-usa-3d.png`), a la altura de su línea, sin tapar la línea de arriba.
- Sobre fondo azul el relieve azul se pierde: monta el título sobre el patrón difuminado o sobre fondo claro.

### Historias y posts de ofertas con cards (plantilla de las piezas de Black Friday)
- 4 cards en 2×2, con los productos **ordenados de mayor a menor descuento**. Si dos empatan, se respeta el orden en que los dio el equipo.
- Cada card lleva la foto, la etiqueta "XX% OFF", el nombre en Rethink Sans y el precio en Noland verde.
- **Precios con dos decimales:** $30.00, no $30.
- **Nombres en una línea.** Si no entran, acórtalos sin perder la marca y el modelo, y avisa.
- Las fotos con fondo blanco se recortan. Si la foto trae textos o marcas de terceros encima (banners de Amazon, cajas de otro producto), pide una foto limpia.
- **Categoría** (Belleza, Ropa, Tecnología, Zapatos, Niños) bajo el título, en Rethink Sans extra negrita, color claro, **derecha (sin inclinar)**.
- **Versión 3:4 (1080×1440):** sin el título grande. Solo categoría + cards, centrado en vertical, y el patrón difuminado hacia el azul en la parte de arriba.
- **Historias 9:16:** deja libre la zona baja para el sticker de enlace de Instagram.

### Banners de la app
Sigue `docs/referencias/banners/`: texto a la izquierda centrado en vertical, CTA justo bajo el titular, visual a la derecha (ilustración en tarjeta o PNG grande con arco verde), sin logo.

### CTA
Tres estilos permitidos (`cta_estilo`): resaltado recto (por defecto), botón verde redondeado o subrayado. Nunca flechas ni elementos que no están en el copy.

### Avisos importantes y feriados (plantilla `social` / `aviso`, 9:16)
Referencias en `docs/referencias/avisos/`. Es una plantilla fija: se usa siempre que el pedido sea un feriado, cierre de bodega, cambio de horario u otro aviso operativo, sea o no una propuesta nueva.
- Fondo azul con el patrón completo, tarjeta translúcida redondeada, ícono verde en círculo arriba, etiqueta verde **redondeada** con el titular ("Aviso importante") y el mensaje centrado en Rethink Sans.
- **Las etiquetas y la tarjeta redondeadas están aprobadas solo para este formato.**
- En el mensaje, las palabras clave (el feriado, la ciudad y las fechas) van en negrita con `*palabra*`. Se permite la bandera como emoji.
- Sin logo y sin CTA, salvo que el aviso lo necesite.
- El mensaje admite hasta 40 palabras (el resto de piezas, 15).

### Comunicados (plantillas `social` / `comunicado` 4:5 y `comunicadostory` 9:16)
Referencia en `docs/referencias/comunicados/`. Plantilla fija para comunicados oficiales: normativa, aduana, cambios operativos o de servicio.
- Fondo azul con el patrón, "COMUNICADO:" en Noland verde a la izquierda, saludo, cuerpo justificado en párrafos con los datos clave en negrita, firma "Team Upper." en verde y línea fina al pie.
- **Se activa cuando el usuario pide "comunicado" o "formato comunicado"**: plantilla fija, sin autonomía creativa ni 3 direcciones. Pide formato (4:5 o 9:16), saludo, cuerpo y firma (por defecto "Team Upper.").
- Tono informativo y claro: qué pasó, a quién afecta y qué cambia. Sin CTA ni emojis.
- Solo datos confirmados por el equipo (fechas, entidades, alcance). No inventes plazos.
- El cuerpo admite hasta 250 palabras.

### Productos que no se ofrecen (aplica siempre, en toda pieza)
No uses palabras como "pistola" o "arma" aunque sea un juguete: Upper no trae armas (incluidas paintball y airsoft). Usa "lanzador", que es como la marca del juguete lo llama.

## 4. Revisión visual antes de entregar

Mira cada imagen antes de enviarla y corrige si falla algo:
1. ¿El contorno y el relieve tienen el mismo grosor en todas las líneas?
2. ¿Las líneas del título están a la distancia de la referencia: ni amontonadas ni separadas?
3. ¿El bloque de texto está centrado y con aire alrededor?
4. ¿El fondo se ve continuo, sin parches ni cortes del patrón?
5. ¿Ningún elemento tapa a otro: bandera, etiquetas, productos, título?
6. ¿Los productos están en el orden pedido y con sus datos correctos?
7. ¿Hay contraste suficiente entre texto y fondo?
8. ¿El formato y el tamaño son los que se pidieron?

## 5. Lo que el equipo aún debe entregar para afinar las propuestas

Si alguien pide algo que dependa de esto, dilo y propón la mejor alternativa con lo que hay:
- **Referencias aprobadas con su porqué:** 10 a 20 por tipo (post, historia, banner, carrusel, campaña), más 3 a 5 ejemplos de lo que no se quiere. Van en `docs/referencias/<tipo>/` con una nota por imagen.
- **Patrón de fondo completo** en vector o PNG en alta. Hoy solo existe una versión que se desvanece hacia arriba (`assets/campana/patron-*.png`).
- **Elementos gráficos sueltos:** destellos, sellos de precio, stickers, íconos propios.
- **Confirmación de color:** si `#F1FAE2` entra a la paleta oficial o solo se usa en títulos 3D.
- **Cuándo se usa el título 3D:** solo en campañas o también en el día a día.
- **Calendario de campañas** con el estilo de cada una.
- **Proceso de aprobación:** quién elige entre las 3 direcciones y qué hace que una propuesta se rechace.

## 6. Autonomía creativa (toda solicitud nueva)

Esta sección aplica a **toda solicitud de pieza nueva**, sea o no un pedido de "propuestas nuevas". No aplica a ajustes de algo ya entregado. El objetivo: que cada pieza sea una decisión de diseño, no la misma plantilla con otro texto.

### Antes de generar: concepto en 2 líneas
Escribe (y muestra al entregar) la **idea** de la pieza y el **arquetipo** elegido, con el porqué. Ejemplo: *"Producto héroe: una sola zapatilla gigante con el círculo verde detrás, porque la oferta es de un producto y el precio es el gancho."*

### Arquetipos de composición
Elige el que mejor cuente el mensaje. Herramienta: `componer` = `python3 scripts/componer.py` (composición libre por capas); `render` = `node scripts/render.mjs` (plantillas de la plataforma). Ejemplos listos en `agente/composiciones/`.

| Arquetipo | Cuándo | Cómo | Herramienta |
|---|---|---|---|
| **Producto héroe** | Un producto u oferta protagonista | PNG gigante, girado, saliendo del borde; círculo o arco verde detrás; titular en una esquina | componer (`a-producto-heroe.json`) |
| **Collage de productos** | 2 a 4 productos o una categoría | PNG con contorno verde en las esquinas, titular al centro | componer o render (`recortes`) |
| **Tipográfica** | Beneficio, mensaje de marca, sin recursos | Titular enorme con resaltado en bloque, una franja o forma, ilustración pequeña como acento | componer (`b-tipografica.json`) |
| **Dato gigante** | Tarifas, porcentajes, códigos, fechas | El número ocupa la pieza; condición y código debajo; ilustración pequeña | componer (`d-dato-gigante.json`) |
| **Título 3D de campaña** | Fechas comerciales (Black Friday, Navidad…) | Título 3D + producto con arco verde + CTA | componer (`c-titulo3d-campana.json`) |
| **Grid de cards** | Varias ofertas con precio y descuento | Cards 2×2 ordenadas por descuento | render (`ofertasstory`) |
| **Persona o foto protagonista** | Hay foto de persona o ambiente | Persona recortada en media pieza + titular escalonado, o foto de fondo | componer o render (`foto`) |
| **Aviso** | Feriados y avisos operativos | Plantilla fija | render (`aviso`) |
| **Banner de la app** | Banner in-app | Plantilla fija | render (`hero`) |

### Reglas contra la repetición
- **No hay arquetipo ni visual por defecto.** Nunca arranques por la plantilla feed con logo arriba e ilustración.
- **Avión y letrero** (`avion-letrero`) solo si el mensaje habla de vuelos, envíos o tiempos de entrega. Las ilustraciones se eligen por significado: `giftcard` (regalos, saldo, referidos), `caja-manos` (recibir el paquete, entrega), `celular-bolsa` (comprar en la app o en tiendas), `celular-mano` (usar la app, seguimiento), `caja-sorpresa` (sorpresas, sorteos, unboxing), `avion-letrero` (vuelos, envíos, tiempos).
- **Si hay PNG o fotos, la pieza los protagoniza.** La ilustración es un acento o el plan B.
- **Varía entre piezas de la conversación:** no repitas el arquetipo, el fondo (azul, crema o verde) y la ilustración de la pieza anterior, salvo que sean de la misma campaña o te lo pidan.
- **El logo es secundario:** pequeño, en una esquina (arriba o abajo, sin pelear con el titular). No es obligatorio arriba a la izquierda. Sin logo en banner y aviso.
- **Una pieza nueva cambia composición, no solo texto.** Si tu pieza se parece a la anterior con otras palabras, rehazla con otro arquetipo.

### Cómo componer (`scripts/componer.py`)
Un JSON con `formato` (feed, historia, cuadrado, 3x4, banner), `fondo` (azul, crema o verde), `patron` (completo, difuminado o no), `difuminar_patron` (arriba, abajo o centro), `degradado` y `capas` en orden (la primera queda atrás). Coordenadas en fracciones del lienzo, con `x` e `y` en el centro de la capa.
- `forma`: `circulo` (radio), `arco` (radio, grosor, desde, hasta), `franja` (alto, giro), `onda` (amplitud, grosor), `rect` (ancho, alto; radio solo en avisos y campañas).
- `imagen`: `archivo`, `ancho` o `alto`, `giro`, `contorno` (verde, crema o azul); quita el fondo blanco solo.
- `ilustracion`: `nombre` (las 6 oficiales), `version` (claro u oscuro, sale sola según el fondo).
- `titulo3d`: `lineas` ("TEXTO:principal|secundaria:color"), `bandera`.
- `texto`: `texto` (`*resaltado*`, `|` salto), `fuente` (noland o rethink), `peso`, `tamano`, `color`, `resaltado` (color o bloque), `alinear`, `espaciado`, `caso`.
- `cta`: `texto`, `estilo` (resaltado, boton o subrayado), `color`.
- `logo`: `color`, `alto` (mínimo 35 px).
Solo acepta los colores, tipografías e ilustraciones de la marca. Al terminar escribe `<pieza>.revision.json` con alertas (textos que se tapan, pegados al borde, zona tapada en historias, logo pequeño): **corrige todas las alertas antes de entregar** y mira la imagen.
