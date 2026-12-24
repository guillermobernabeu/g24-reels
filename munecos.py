"""Movimiento de los muñecos (caricaturas): monta las piezas de media/munecos/<nombre>/ en cada fotograma.

draw(img, nombre, x, base_y, alto, t, ...)  t = segundos desde que entra. Respiran, parpadean, mueven cabeza y brazos y
entran con un muelle desde abajo. Gestos: "saluda", "explica", "duda", "senala", "brazos", "quieto".
"""
import functools, math, os
from PIL import Image

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "media", "munecos")
NECK, SH = (450, 612), ((272, 712), (628, 712))
HEAD = 1.3                                      # cabeza grande, de caricatura
PIV, ELB = (100, 60), 172                       # giro del brazo y distancia hombro-codo


@functools.lru_cache(None)
def piece(name, k, s):
    im = Image.open(os.path.join(DIR, name, k + ".png")).convert("RGBA")
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)


@functools.lru_cache(400)
def face(name, s, closed, mouth, up):
    im = piece(name, "cabeza", s).copy()
    im.alpha_composite(piece(name, "ojos_c" if closed else "ojos", s))
    im.alpha_composite(piece(name, "boca_" + mouth, s))
    b = piece(name, "cejas", s)
    if up:
        c = Image.new("RGBA", b.size)
        c.paste(b, (0, -up))
        b = c
    im.alpha_composite(b)
    im.alpha_composite(piece(name, "delante", s))
    return im


def spin(im, ang, piv, pad):
    """Gira alrededor de piv con margen; devuelve (imagen, desplazamiento de piv)."""
    big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad))
    big.paste(im, (pad, pad))
    c = (piv[0] + pad, piv[1] + pad)
    return big.rotate(ang, Image.BICUBIC, center=c), c


def arm(lay, name, s, side, a, b, dy):
    """a = ángulo del brazo, b = del antebrazo (grados desde la vertical hacia fuera)."""
    sg = -1 if side == 0 else 1
    x, y = SH[side][0] * s, SH[side][1] * s + dy
    pad = round(210 * s)
    u, f = piece(name, "brazo", s), piece(name, "ante", s)
    if side == 0:
        u, f = u.transpose(Image.FLIP_LEFT_RIGHT), f.transpose(Image.FLIP_LEFT_RIGHT)
    ra = math.radians(a)
    ex, ey = x + sg * math.sin(ra) * ELB * s, y + math.cos(ra) * ELB * s
    piv = (PIV[0] * s, PIV[1] * s)
    for im, ang, px, py in ((f, b, ex, ey), (u, a, x, y)) if abs(b) < 100 else ((u, a, x, y), (f, b, ex, ey)):
        r, c = spin(im, sg * ang, piv, pad)
        _over(lay, r, round(px - c[0]), round(py - c[1]))
    rb = math.radians(b)
    return ex + sg * math.sin(rb) * 210 * s, ey + math.cos(rb) * 210 * s


def _over(base, im, x, y):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(base.width, x + im.width), min(base.height, y + im.height)
    if x1 > x0 and y1 > y0:
        base.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


def spring(t, d=0.55):
    """0→1 con un rebote."""
    if t <= 0:
        return 0.0
    return 1 - math.exp(-7.5 * t / d * 0.75) * math.cos(9.5 * t / d * 0.62)


GEST = {  # (brazo izq, antebrazo izq, brazo dcho, antebrazo dcho) según el tiempo
    "quieto": lambda t: (10, 4 + 2 * math.sin(t * 2), 10, 4 - 2 * math.sin(t * 2)),
    "saluda": lambda t: (10, 4, 62, 158 + 20 * math.sin(t * 9) * math.exp(-max(0, t - 1.8) * 1.5)),
    "explica": lambda t: (28 + 6 * math.sin(t * 3.1), 118 + 14 * math.sin(t * 4.3), 28 + 6 * math.sin(t * 2.7 + 1), 118 + 16 * math.sin(t * 3.9 + 2)),
    "duda": lambda t: (34 + 3 * math.sin(t * 3), 106 + 4 * math.sin(t * 3), 34 + 3 * math.sin(t * 3), 106 + 4 * math.sin(t * 3)),
    "senala": lambda t: (10, 4, 74 + 3 * math.sin(t * 5), 82 + 5 * math.sin(t * 5)),
    "senala_izq": lambda t: (74 + 3 * math.sin(t * 5), 82 + 5 * math.sin(t * 5), 10, 4),
    "brazos": lambda t: (120 + 8 * math.sin(t * 8), 166 + 8 * math.sin(t * 8), 120 - 8 * math.sin(t * 8), 166 - 8 * math.sin(t * 8)),
}


def render(name, h, t, gest="quieto", talk=False, mouth="s", seed=0, flip=False):
    """Imagen RGBA del muñeco (con margen a los lados) y manos. h = alto en píxeles de las 1100 unidades."""
    s = round(h / 1100, 4)
    m = round(260 * s)                          # margen para los brazos abiertos
    lay = Image.new("RGBA", (round(900 * s) + 2 * m, round(1100 * s) + m))
    core = Image.new("RGBA", lay.size)
    bre = math.sin(t * 2.6 + seed) * 5 * s
    # los brazos se calculan en coordenadas del lienzo con margen
    a = GEST[gest](t)
    k = min(1, max(0, (t - 0.12) / 0.4))
    k = k * k * (3 - 2 * k)
    r = GEST["quieto"](t)
    a = [r[i] + (a[i] - r[i]) * k for i in range(4)]
    sub = Image.new("RGBA", lay.size)
    hands = []
    for side in (0, 1):
        hx, hy = _arm_at(sub, name, s, side, a[side * 2], a[side * 2 + 1], m, bre)
        hands.append((hx, hy))
    bl = (t + seed * 1.7) % 2.9
    closed = 2.72 < bl < 2.86
    if talk:
        mouth = "asoa"[int(t * 11 + seed) % 4]
    ang = 3.2 * math.sin(t * 2.1 + seed) + (2.2 * math.sin(t * 8) if talk else 0)
    if gest == "duda":
        ang += 7 * k
    up = round((13 if gest in ("duda", "brazos") or talk and math.sin(t * 5) > 0 else 0) * s * k)
    sh = round(s * HEAD, 4)
    f = face(name, sh, closed, mouth, round(up * HEAD)).rotate(ang, Image.BICUBIC, center=(NECK[0] * sh, NECK[1] * sh))
    raised = max(a[1], a[3]) > 100
    pos = (round(m + NECK[0] * (s - sh)), round(m + NECK[1] * (s - sh) + 14 * s + bre * 1.6 - abs(math.sin(t * 4)) * (6 * s if talk else 0)))
    _over(core, piece(name, "detras", sh).rotate(ang * 0.7, Image.BICUBIC, center=(NECK[0] * sh, NECK[1] * sh)), *pos)
    _over(core, piece(name, "torso", s), m, round(m + bre * 0.5))
    if not raised:
        core.alpha_composite(sub)
    _over(core, f, *pos)
    if raised:
        core.alpha_composite(sub)
    if flip:
        core = core.transpose(Image.FLIP_LEFT_RIGHT)
        hands = [(core.width - x, y) for x, y in hands][::-1]
    return core, m, hands


def _arm_at(lay, name, s, side, a, b, m, dy):
    global SH
    old = SH
    SH = tuple((x + m / s, y + m / s) for x, y in old)
    try:
        return arm(lay, name, s, side, a, b, dy)
    finally:
        SH = old


def draw(img, name, x, base, h, t, out=None, clip=None, **kw):
    """Pega el muñeco centrado en x con la parte de abajo en base. out = segundos que quedan (sale hacia abajo).
    clip = línea por debajo de la cual no se ve (sale de detrás de una tarjeta)."""
    if t <= 0:
        return None
    im, m, hands = render(name, h, t, **kw)
    k = spring(t)
    if out is not None and out < 0.3:
        k *= max(0, out / 0.3) ** 1.5 if out > 0 else 0
    px = round(x - im.width / 2)
    py = round(base - im.height + (1 - k) * (h + 40))
    bot = clip if clip is not None else base
    vis = min(im.height, bot - py)
    if vis <= 0:
        return None
    im = im.crop((0, 0, im.width, vis))
    img.paste(im, (px, py), im)
    return [(px + a, py + b) for a, b in hands]


def sheet(names, out):
    w, h = 420, 520
    cols = 5
    bg = Image.new("RGB", (w * cols, h * math.ceil(len(names) / cols)), (120, 150, 175))
    gs = ["saluda", "explica", "duda", "senala", "brazos", "quieto"]
    for i, n in enumerate(names):
        c = Image.new("RGB", (w, h), (120, 150, 175))
        draw(c, n, w / 2, h, 440, 1.0 + i * 0.13, gest=gs[i % 6], talk=i % 3 == 1)
        bg.paste(c, (i % cols * w, i // cols * h))
    bg.save(out, quality=88)


if __name__ == "__main__":
    sheet(sorted(x for x in os.listdir(DIR) if os.path.isdir(os.path.join(DIR, x))), os.path.join(DIR, "hoja.jpg"))
