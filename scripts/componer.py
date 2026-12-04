#!/usr/bin/env python3
"""Composición libre por capas para propuestas nuevas de Upper.

El agente arma la pieza desde cero (no desde una plantilla) con piezas de marca: fondo y patrón, formas
(círculo, arco, franja, onda), PNG recortados, ilustraciones oficiales, título 3D, textos, CTA y logo.
Solo deja usar los colores y las tipografías de la marca, y revisa la pieza al final (revision.json).

Requiere solo Pillow:  pip install pillow
Uso:   python3 scripts/componer.py agente/entradas/mi-composicion.json
Ejemplos: agente/composiciones/*.json   ·   Guía: agente/conocimiento/direccion-de-arte.md (sección 6)

Coordenadas: x, y, ancho y alto son fracciones del lienzo (0 a 1); x, y marcan el CENTRO de la capa.
Las capas se dibujan en orden: la primera queda atrás.
"""
import json, os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from titulo3d import render_titulo, parse_linea  # noqa: E402

PAL = {"azul": (20, 29, 48), "verde": (205, 245, 163), "crema": (240, 255, 232), "claro": (0xF1, 0xFA, 0xE2)}
TAMANOS = {"feed": (1080, 1350), "historia": (1080, 1920), "cuadrado": (1080, 1080), "3x4": (1080, 1440), "banner": (1059, 465)}
NOLAND = os.path.join(ROOT, "fonts", "Noland-Bold.otf")
RETHINK = os.path.join(ROOT, "fonts", "RethinkSans-Variable.ttf")
ILUS = ["giftcard", "caja-manos", "celular-bolsa", "celular-mano", "caja-sorpresa", "avion-letrero"]
PATRONES = {"completo": "assets/avisos/patron-completo-9x16.png", "difuminado": "assets/campana/patron-9x16.png"}


def col(name, alpha=255):
    if name not in PAL: raise SystemExit(f"Color no permitido: {name}. Usa: {', '.join(PAL)}")
    return PAL[name] + (alpha,)


def font(kind, size, peso=700):
    if kind == "noland": return ImageFont.truetype(NOLAND, size)
    f = ImageFont.truetype(RETHINK, size)
    try: f.set_variation_by_axes([peso])
    except Exception: pass
    return f


def cover(img, W, H):
    k = max(W / img.width, H / img.height); im = img.resize((math.ceil(img.width * k), math.ceil(img.height * k)), Image.LANCZOS)
    return im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))


def knock_white(img):
    """Quita el fondo blanco conectado a los bordes (fotos de tienda sin transparencia)."""
    a = img.getchannel("A")
    if a.getextrema()[0] < 250: return img
    rgb = img.convert("RGB"); W, H = rgb.size; MAG = (255, 0, 255)
    for xy in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1), (W // 2, 0), (W // 2, H - 1), (0, H // 2), (W - 1, H // 2)]:
        if min(rgb.getpixel(xy)) > 235: ImageDraw.floodfill(rgb, xy, MAG, thresh=28)
    mask = Image.eval(ImageChops.difference(rgb, Image.new("RGB", rgb.size, MAG)).convert("L"), lambda v: 255 if v > 8 else 0)
    img = img.copy(); img.putalpha(ImageChops.multiply(a, mask)); return img


def silueta(img, color, grosor):
    a = img.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    k = max(3, int(grosor) | 1); big = a.filter(ImageFilter.MaxFilter(k))
    pad = k
    out = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
    big2 = Image.new("L", out.size, 0); big2.paste(a, (pad, pad)); big2 = big2.filter(ImageFilter.MaxFilter(k))
    out.paste(Image.new("RGBA", out.size, col(color)), (0, 0), big2); out.alpha_composite(img, (pad, pad)); return out


def place(canvas, img, L, W, H, boxes, name):
    """Escala img al ancho (o alto) pedido, la gira y la pega con centro en x,y."""
    if "ancho" in L: k = L["ancho"] * W / img.width
    elif "alto" in L: k = L["alto"] * H / img.height
    else: k = 1
    if "alto" in L and "ancho" in L: k = min(L["ancho"] * W / img.width, L["alto"] * H / img.height)
    img = img.resize((max(1, int(img.width * k)), max(1, int(img.height * k))), Image.LANCZOS)
    if L.get("giro"): img = img.rotate(-L["giro"], resample=Image.BICUBIC, expand=True)
    x, y = int(L.get("x", .5) * W - img.width / 2), int(L.get("y", .5) * H - img.height / 2)
    canvas.alpha_composite(img, (x, y)) if x >= 0 and y >= 0 else canvas.paste(img, (x, y), img)
    bb = img.getbbox()
    if bb: boxes.append((name, (x + bb[0], y + bb[1], x + bb[2], y + bb[3]), L.get("tipo")))
    return img


def rich_words(txt):
    """*resaltado*  y  | salto de línea."""
    out, hi = [], False
    for part in txt.replace("|", " \n ").split("*"):
        for w in part.split(" "):
            if w == "\n": out.append(("\n", hi))
            elif w: out.append((w, hi))
        hi = not hi
    return out


def draw_text(canvas, L, W, H, boxes, warns, bg_dark):
    kind = L.get("fuente", "rethink"); txt = L["texto"]
    if kind == "noland": txt = txt.upper()
    caso = L.get("caso")
    if caso == "mayusculas": txt = txt.upper()
    elif caso == "minusculas": txt = txt.lower()
    words = rich_words(txt); maxw = L.get("ancho", .8) * W
    size = int(L.get("tamano", .06) * W); peso = L.get("peso", 700 if kind == "rethink" else 700)
    color = col(L.get("color", "crema" if bg_dark else "azul")); hicol = L.get("color_resaltado", "verde")
    modo = L.get("resaltado", "color")       # color | bloque (fondo verde recto)
    sp_extra = L.get("espaciado", 0)
    d = ImageDraw.Draw(canvas)
    while True:
        f = font(kind, size, peso); fb = font(kind, size, 800) if kind == "rethink" else f
        sp = d.textlength(" ", font=f) + sp_extra * size
        lines, cur, cw = [], [], 0
        for w, hi in words:
            if w == "\n": lines.append((cur, cw)); cur, cw = [], 0; continue
            ww = d.textlength(w, font=fb if hi else f) + sp_extra * size * (len(w) - 1)
            add = cw + sp + ww if cur else ww
            if cur and add > maxw: lines.append((cur, cw)); cur, cw = [(w, hi, ww)], ww
            else: cur.append((w, hi, ww)); cw = add
        if cur: lines.append((cur, cw))
        if all(lw <= maxw for _, lw in lines) or size < 14: break
        size = int(size * .94)
    lh = size * L.get("interlineado", 1.08 if kind == "noland" else 1.2)
    tot = lh * len(lines); y = L.get("y", .5) * H - tot / 2; al = L.get("alinear", "centro")
    x0 = L.get("x", .5) * W; minx, miny, maxx = 1e9, y, 0
    for ln, lw in lines:
        x = x0 - lw / 2 if al == "centro" else (x0 - maxw / 2 if al == "izquierda" else x0 + maxw / 2 - lw)
        for j, (w, hi, ww) in enumerate(ln):
            ff = fb if hi else f
            ext = sp if hi and j + 1 < len(ln) and ln[j + 1][1] else 0
            if hi and modo == "bloque":
                on_green = L.get("sobre", "verde" if not bg_dark and canvas.getpixel((int(min(W - 1, max(0, x))), int(min(H - 1, max(0, y + lh / 2)))))[:3] == PAL["verde"] else "") == "verde"
                d.rectangle((x - size * .08, y + lh / 2 - size * .52, x + ww + ext + size * .08, y + lh / 2 + size * .5), fill=col("azul" if on_green else "verde"))
                c = col("verde" if on_green else "azul")
            else: c = col(hicol) if hi else color
            if sp_extra:
                xx = x
                for ch in w: d.text((xx, y + lh / 2), ch, font=ff, fill=c, anchor="lm"); xx += d.textlength(ch, font=ff) + sp_extra * size
            else: d.text((x, y + lh / 2), w, font=ff, fill=c, anchor="lm")
            x += ww + sp
        minx = min(minx, x0 - lw / 2 if al == "centro" else (x0 - maxw / 2 if al == "izquierda" else x0 + maxw / 2 - lw)); maxx = max(maxx, x - sp)
        y += lh
    boxes.append((L.get("nombre", "texto"), (int(minx), int(miny), int(maxx), int(y)), "texto"))
    if size < W * .022: warns.append(f"El texto «{L['texto'][:30]}» queda muy pequeño ({size}px): acórtalo o dale más ancho.")


def draw_cta(canvas, L, W, H, boxes, bg_dark):
    txt = L["texto"].upper(); est = L.get("estilo", "resaltado"); size = int(L.get("tamano", .05) * W)
    f = font("noland", size); d = ImageDraw.Draw(canvas); tw = d.textlength(txt, font=f)
    cx, cy = L.get("x", .5) * W, L.get("y", .85) * H
    if est == "boton":
        pw, ph = tw + size * 2.2, size * 2.1
        d.rounded_rectangle((cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2), int(ph * .28), fill=col("verde"))
        d.text((cx, cy), txt, font=f, fill=col("azul"), anchor="mm"); box = (cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2)
    elif est == "subrayado":
        c = col(L.get("color") or ("verde" if bg_dark else "azul")); d.text((cx, cy), txt, font=f, fill=c, anchor="mm")
        d.rectangle((cx - tw / 2, cy + size * .55, cx + tw / 2, cy + size * .55 + max(3, size * .09)), fill=c); box = (cx - tw / 2, cy - size * .6, cx + tw / 2, cy + size * .7)
    else:
        d.rectangle((cx - tw / 2 - size * .12, cy - size * .58, cx + tw / 2 + size * .12, cy + size * .52), fill=col("verde"))
        d.text((cx, cy), txt, font=f, fill=col("azul"), anchor="mm"); box = (cx - tw / 2, cy - size * .6, cx + tw / 2, cy + size * .6)
    boxes.append(("cta", tuple(int(v) for v in box), "cta"))


def draw_forma(canvas, L, W, H):
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    c = col(L.get("color", "verde"), int(255 * L.get("opacidad", 1)))
    f = L["forma"]; x, y = L.get("x", .5) * W, L.get("y", .5) * H
    if f == "circulo":
        r = L.get("radio", .4) * W; d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    elif f == "arco":
        r = L.get("radio", .45) * W; g = int(L.get("grosor", .07) * W)
        d.arc((x - r, y - r, x + r, y + r), L.get("desde", 180), L.get("hasta", 360), fill=c, width=g)
    elif f == "franja":
        h = L.get("alto", .12) * H; ang = L.get("giro", 0)
        band = Image.new("RGBA", (int(W * 2), int(h)), c); band = band.rotate(-ang, expand=True, resample=Image.BICUBIC)
        layer.alpha_composite(band, (int(x - band.width / 2), int(y - band.height / 2)))
    elif f == "onda":
        pts = []; amp = L.get("amplitud", .12) * H; g = L.get("grosor", .25) * H
        for i in range(0, W + 41, 20):
            pts.append((i, y + amp * math.sin(i / W * math.pi * 1.2 + L.get("fase", 0))))
        poly = pts + [(px, py + g) for px, py in reversed(pts)]
        d.polygon(poly, fill=c)
    elif f == "rect":
        w, h = L.get("ancho", .5) * W, L.get("alto", .2) * H; r = int(L.get("radio", 0) * W)
        box = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        (d.rounded_rectangle(box, r, fill=c) if r else d.rectangle(box, fill=c))
    canvas.alpha_composite(layer)


def main(path):
    spec = json.load(open(path)); base = os.path.dirname(os.path.abspath(path))
    W, H = TAMANOS.get(spec.get("formato"), None) or tuple(spec.get("tamano", (1080, 1350)))
    fondo = spec.get("fondo", "azul"); bg_dark = fondo == "azul"
    canvas = Image.new("RGBA", (W, H), col(fondo)); boxes, warns = [], []
    # degradado suave (solo con patrón)
    pat = spec.get("patron", "completo")
    if spec.get("degradado") and pat != "no":
        top = PAL[fondo]; bot = (52, 73, 107) if bg_dark else (212, 243, 188)
        g = Image.new("RGBA", (1, 256)); [g.putpixel((0, i), tuple(int(top[j] + (bot[j] - top[j]) * max(0, (i / 255 - .45) / .55)) for j in range(3)) + (255,)) for i in range(256)]
        canvas.alpha_composite(g.resize((W, H)))
    if pat != "no":
        p = Image.open(os.path.join(ROOT, PATRONES[pat])).convert("RGBA")
        a = cover(p, W, H).getchannel("A").point(lambda v: int(v * (spec.get("intensidad_patron", .6 if bg_dark else .35))))
        tint = Image.new("RGBA", (W, H), (74, 95, 128, 255) if bg_dark else (143, 174, 138, 255)); tint.putalpha(a); canvas.alpha_composite(tint)
        fade = spec.get("difuminar_patron")   # "arriba" | "abajo" | "centro": el patrón se funde con el fondo
        if fade:
            m = Image.new("L", (1, 256))
            for i in range(256):
                t = i / 255; v = {"arriba": max(0, 1 - t / .45), "abajo": max(0, (t - .55) / .45), "centro": max(0, 1 - abs(t - .5) / .3)}[fade]
                m.putpixel((0, i), int(255 * min(1, v)))
            solid = Image.new("RGBA", (W, H), col(fondo)); solid.putalpha(m.resize((W, H))); canvas.alpha_composite(solid)
    logo_h = 0
    for i, L in enumerate(spec.get("capas", [])):
        t = L["tipo"]; name = L.get("nombre", f"{t}{i}")
        if t == "forma": draw_forma(canvas, L, W, H)
        elif t == "imagen":
            img = Image.open(os.path.join(base, L["archivo"]) if not os.path.isabs(L["archivo"]) else L["archivo"]).convert("RGBA")
            if L.get("quitar_blanco", True): img = knock_white(img)
            img = img.crop(img.getbbox())
            if L.get("contorno"): img = silueta(img, L["contorno"], L.get("grosor_contorno", max(img.width, img.height) * .03))
            place(canvas, img, L, W, H, boxes, name)
        elif t == "ilustracion":
            if L["nombre"] not in ILUS: raise SystemExit(f"Ilustración no oficial: {L['nombre']}. Usa: {', '.join(ILUS)}")
            v = L.get("version", "oscuro" if bg_dark else "claro")
            img = Image.open(os.path.join(ROOT, "assets/png/ilustraciones", f"{L['nombre']}_{v}.png")).convert("RGBA"); img = img.crop(img.getbbox())
            place(canvas, img, L, W, H, boxes, L["nombre"]); boxes[-1] = boxes[-1][:2] + ("ilustracion",)
        elif t == "titulo3d":
            img = render_titulo([parse_linea(x) for x in L["lineas"]], L.get("bandera", False), L.get("inclinacion", 4), L.get("secundaria", .8))
            place(canvas, img, L, W, H, boxes, "titulo3d")
        elif t == "texto": draw_text(canvas, L, W, H, boxes, warns, bg_dark)
        elif t == "cta": draw_cta(canvas, L, W, H, boxes, bg_dark)
        elif t == "logo":
            c = L.get("color") or ("verde" if bg_dark else "azul")
            img = Image.open(os.path.join(ROOT, "assets/png/logo", f"upper-logo-{c}.png")).convert("RGBA"); img = img.crop(img.getbbox())
            L = {"alto": L.get("alto", .035), **L}; L.pop("ancho", None) if "alto" in L else None
            out = place(canvas, img, L, W, H, boxes, "logo"); logo_h = out.height; boxes[-1] = boxes[-1][:2] + ("logo",)
        else: raise SystemExit(f"Tipo de capa desconocido: {t}")
    # revisión automática
    if logo_h and logo_h < 35: warns.append(f"El logo mide {logo_h}px de alto: el mínimo es 35px.")
    TXT = ("texto", "cta", "titulo3d")
    def inter(A, B):
        ix = max(0, min(A[2], B[2]) - max(A[0], B[0])); iy = max(0, min(A[3], B[3]) - max(A[1], B[1]))
        return ix * iy / max(1, min((A[2] - A[0]) * (A[3] - A[1]), (B[2] - B[0]) * (B[3] - B[1])))
    for a in range(len(boxes)):
        for b in range(a + 1, len(boxes)):
            (na, A, ta), (nb, B, tb) = boxes[a], boxes[b]
            if ta not in TXT and tb not in TXT: continue
            lim = .08 if (ta in TXT and tb in TXT) or "logo" in (ta, tb) else (.2 if "ilustracion" in (ta, tb) else .35)
            if inter(A, B) > lim: warns.append(f"«{na}» y «{nb}» se tapan: sepáralos.")
    for n, (x0, y0, x1, y1), t in boxes:
        if t in ("texto", "cta", "titulo3d") and (x0 < W * .03 or x1 > W * .97 or y0 < H * .02 or y1 > H * .98):
            warns.append(f"«{n}» queda pegado al borde o se sale de la pieza.")
    if spec.get("formato") == "historia":
        for n, (x0, y0, x1, y1), t in boxes:
            if t in ("texto", "cta", "titulo3d") and (y0 < H * .1 or y1 > H * .86): warns.append(f"«{n}» cae en la zona que tapa la interfaz de historias.")
    out = spec.get("salida") or os.path.join(ROOT, "salidas", "composiciones", os.path.splitext(os.path.basename(path))[0] + ".png")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    canvas.convert("RGB").save(out)
    rev = {"archivo": out, "tamano": f"{W}x{H}", "alertas": warns, "capas": [{"nombre": n, "caja": b} for n, b, _ in boxes]}
    json.dump(rev, open(os.path.splitext(out)[0] + ".revision.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"ok": True, "archivo": out, "alertas": warns}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    for p in sys.argv[1:]: main(p)
