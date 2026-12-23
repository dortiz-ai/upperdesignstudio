# Upper: lineamientos de marca (Brandbook 2025 + decisiones del equipo)

## Colores
- Solo tres: Upper Dark Blue `#141D30`, Green `#CDF5A3` y Cream Green `#F0FFE8`.
- Dos combinaciones aprobadas:
  - **Verde + azul oscuro:** fondo azul, texto crema, resaltados en verde.
  - **Azul oscuro + claro Upper:** fondo crema, texto azul, resaltado con marcador verde.
- Siempre se entregan las dos.

## Tipografías
- **Noland Bold:** titulares, destacado y CTA, **siempre en mayúsculas**.
- **Rethink Sans:** cuerpo, subtítulos, antetítulo (en mayúsculas espaciadas), notas y legal.
- No hay tipografías de reemplazo.

## Logo
- Vector oficial, sin deformar, girar, sombrear ni recolorear.
- Va verde sobre azul, y azul sobre verde o crema.
- Mínimo 35 px en pantalla y 0,5 cm impreso.
- Nunca sobre fondos fotográficos: en Foto de fondo y Video va en una pestaña sólida y se puede ocultar.

## CTA y bloques
- **CTA en Noland con uno de tres estilos** (`cta_estilo`): `resaltado` (verde de esquinas rectas, como las palabras con `*`; por defecto), `boton` (botón verde redondeado, como en las referencias) o `subrayado`.
- Fuera del CTA, sin bloques redondeados con texto (salvo las excepciones de campaña).
- Nada de flechas ni elementos que no estén en el copy.
- Antetítulo, destacado, fecha y código van como texto, sin cajas.
- Los textos adicionales pueden ir sobre un bloque recto (azul, verde o crema) y llevar borde.

## Ilustraciones
- Solo las 6 oficiales: `giftcard`, `caja-manos`, `celular-bolsa`, `celular-mano`, `caja-sorpresa` y `avion-letrero`.
- Se usa la versión clara u oscura según el fondo. No se dibujan otras.

## Visuales de producto
- **Foto de producto:** un PNG sin fondo sobre la tarjeta.
- **Productos recortados:** de 1 a 4 PNG sin fondo, grandes y algo girados. Se mueven libremente y pueden llevar silueta: contorno, línea separada o sombra plana.
- **Cards de producto:** hasta 3, tipo tienda, con foto, precio, precio anterior tachado y nombre. Si la foto ya trae los precios, se muestra completa.
- **Foto de fondo:** foto a sangre solo en esa plantilla, con el texto de marca abajo.

## Prohibido
- Degradados fuertes o de colores fuera de la paleta. Se permite un degradado suave en el fondo con el patrón ilustrado (`degradado: true`), hacia un tono más claro de la misma familia.
- Sombras difusas (solo sombra plana).
- Fondos fotográficos completos, salvo la plantilla Foto de fondo.
- Más de 2 emojis en la gráfica. En el mensaje de WhatsApp o push sí van.

## Copy
- **Tono:** joven, directo, cómplice y con energía. Suena a alguien que te da un tip, no a una empresa.
  - **Activación:** sorpresivo y casi travieso.
  - **Retención:** contextual (tienda, temporada, quincena o feriado).
- **Límites:**
  - titular de máximo 7 palabras;
  - subtítulo de máximo 15;
  - un solo CTA, con verbo de acción ("Compra ya", "Aprovecha", "Tráelo", "Usa el código");
  - no sobreinformar: máximo 30 palabras sin contar fecha, código ni legal.
- **Jerarquía dentro de un texto:** `*resaltado*`, `^más grande^`, `~más pequeño~` y `|` para salto de línea.
- **Prohibido:** jerga logística (guía aérea, consolidado, tracking, manifiesto) e inventar montos, descuentos o fechas.
- **Taglines:** "Tus compras, sin fronteras", "Sin fronteras, así de simple", "Todo a un pedido de distancia", "Tú lo compras, nosotros lo traemos", "Hola, soy tu pedido".

## Datos clave por país (detalle en `ecuador.md` y `colombia.md`)
- **Ecuador:**
  - bodegas en Miami y Madrid;
  - tarifas siempre con "+ IVA" (USD 5 + IVA por libra desde EE. UU. y USD 7 + IVA desde España);
  - tasa de USD 20 por orden, que cobra el gobierno, no Upper;
  - 4x4: hasta 8.5 lb y USD 400, con cupo anual de USD 1.600;
  - domicilio a USD 3,50 + IVA (gratis es el retiro en agencia);
  - 7 a 10 días hábiles desde Miami; "en 7 días" es el claim aprobado.
- **Colombia:**
  - solo bodega en Miami (Doral);
  - USD 5 por libra, cobrada por fracción, con entrega a la puerta incluida;
  - desde el 1 de enero de 2027, todos los paquetes pagan IVA del 19 %, sin importar su valor (antes, sin impuestos hasta USD 200); nunca "sin impuestos";
  - Bogotá de 4 a 7 días hábiles después del vuelo y el resto del país de 5 a 10;
  - no hay España ni retiro en agencia.

## Formatos disponibles
- **Redes sociales:** feed 4:5 (1080×1350), historia 9:16 (1080×1920), cuadrado (1080×1080), foto de fondo 4:5 y 9:16. Carrusel de 2 a 10 láminas (no en historias).
- **Comunicado (`comunicado` 4:5 y `comunicadostory` 9:16):** comunicados oficiales de texto largo (normativa, aduana, cambios de servicio). Referencia en `docs/referencias/comunicados/`.
- **Aviso importante (`aviso`, 9:16):** feriados y avisos operativos. Única pieza del día a día con etiqueta y tarjeta redondeadas (excepción aprobada). Referencias en `docs/referencias/avisos/`.
- **Banner in-app:** banner (`hero`, 1059×465), pestaña y cupón. El banner sigue las referencias de `docs/referencias/banners/`: fondo con patrón, texto a la izquierda centrado en vertical, CTA justo bajo el titular, sin logo, y a la derecha ilustración en tarjeta con borde verde o PNG recortados grandes con arco verde detrás.
- **Composiciones con PNG:** `visual: "recortes"` admite hasta 4 PNG sin fondo (productos, cajas, manos, personas). Cada uno se gira (`giro`), se mueve y escala (`disposicion` `p0`…`p3`) y puede llevar silueta. Úsalos siempre que el pedido traiga recursos; las ilustraciones son para cuando no los hay.
- **Imagen WhatsApp:** cuadrado, estado 9:16 y vertical 4:5.
- **Hablador impreso:** A5, A6 y colgante.
- **Video:** feed 4:5 y cuadrado. Solo desde Upper Studio.
