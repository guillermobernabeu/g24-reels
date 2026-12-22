"""Motor v6 (en pruebas) — v5 con cámara y mapa en 3D de verdad.

Qué cambia sobre engine5:
  - cámara con inclinación y giro (vista tipo Google Earth, con horizonte), en vez de mapa plano
  - el país protagonista se levanta del mapa con su bandera (relieve con paredes y sombra)
  - misiles con trayectoria 3D, estela, destello, onda expansiva y temblor de cámara
  - frontera entre dos países que se dibuja sola ("borders")
  - números que suben hasta su cifra en las tarjetas de dato
  - chinchetas con mástil y etiquetas que no se pisan
  - efectos de sonido sincronizados (viaje de cámara, misil, impacto, entrada de tarjetas)
  - subtítulo con el tiempo real de cada palabra si existe v3/<nombre>/words.json

Spec: igual que v5, y además (todo opcional):
  noticia: "cam": [lon, lat, zoom, inclinación, giro]
           "shots": [{"at": ..., "cam": [...], "dur": 1.6}]   movimientos de cámara dentro de la noticia
  elements: "borders": [{"a": "FI", "b": "RU", "at": ..., "dur": 2.0}]
            "missiles": [{"from": [lon,lat], "to": [lon,lat], "at": ..., "dur": 1.2}]
Necesita: numba, opencv-python-headless.
Uso: igual que engine5 (lines, audio, check, sheet, still, part, final, post).
"""
import functools, json, math, os, re, subprocess, sys
import cv2
import numpy as np
from numba import njit, prange
from PIL import Image, ImageDraw

import engine3 as e3
import engine4 as e4
import engine5 as e5
from engine3 import W, H, FPS, F, RED, tw, ease

cv2.setNumThreads(1)
F = e3.F = e4.F = e5.F = functools.lru_cache(None)(e3.F)   # no releer la letra del disco en cada fotograma
FOC = 2600.0                       # focal en píxeles: menor = más perspectiva
CY = e5.CY
LIFT = 0.011                       # altura del país en relieve (radios terrestres)
PITCH, HEAD = 38.0, 0.0            # cámara por defecto en las noticias


# ---------------- cámara ----------------
def full(cam):
    lon, lat, R = cam[:3]
    return lon, lat, R, (cam[3] if len(cam) > 3 else 0.0), (cam[4] if len(cam) > 4 else 0.0)


def basis(cam):
    """Posición de la cámara y sus ejes. El punto (lon, lat) queda siempre en (W/2, CY)."""
    lon, lat, R, pitch, head = full(cam)
    lo, la, p, h = map(math.radians, (lon, lat, pitch, head))
    U = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
    E = np.array([-math.sin(lo), math.cos(lo), 0.0])
    N = np.cross(U, E)
    n = N * math.cos(h) + E * math.sin(h)                 # hacia dónde mira la cámara
    right = E * math.cos(h) - N * math.sin(h)
    back = U * math.cos(p) - n * math.sin(p)              # del punto a la cámara
    up = n * math.cos(p) + U * math.sin(p)
    return U + back * (FOC / R), right, up, -back


def xyz(lon, lat, r=1.0):
    lo, la = np.radians(lon), np.radians(lat)
    return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], -1) * r


def proj_pts(P, cam):
    """Puntos 3D -> píxeles, y si se ven (no los tapa el globo)."""
    C, r, u, f = basis(cam)
    V = P - C
    z = np.maximum(V @ f, 1e-3)
    q = np.stack([W / 2 + V @ r / z * FOC, CY - V @ u / z * FOC], -1)
    d2 = (V * V).sum(-1)
    b = (V * C).sum(-1)
    disc = b * b - d2 * (C @ C - 1)
    hidden = (disc > 0) & ((-b - np.sqrt(np.maximum(disc, 0))) < d2 * 0.9995)
    return q, ~hidden


def project6(lon, lat, cam, clamp=True):
    q, _ = proj_pts(xyz(lon, lat)[None], cam)
    return float(q[0, 0]), float(q[0, 1])


def unproject6(x, y, cam):
    C, r, u, f = basis(cam)
    d = f * FOC + r * (x - W / 2) + u * (CY - y)
    d = d / np.linalg.norm(d)
    b = d @ C
    disc = b * b - (C @ C - 1)
    if disc < 0:
        return None
    p = C + d * (-b - math.sqrt(disc))
    return math.degrees(math.atan2(p[1], p[0])), math.degrees(math.asin(max(-1, min(1, p[2]))))


# ---------------- globo ----------------
@njit(parallel=False, fastmath=True, cache=True)
def _sample(tex, u, v, out):
    h, w = tex.shape[0], tex.shape[1]
    u = min(max(u, 0.0), w - 1.001); v = min(max(v, 0.0), h - 1.001)
    x0 = int(u); y0 = int(v)
    fx = u - x0; fy = v - y0
    for c in range(3):
        a = tex[y0, x0, c] * (1 - fx) + tex[y0, x0 + 1, c] * fx
        b = tex[y0 + 1, x0, c] * (1 - fx) + tex[y0 + 1, x0 + 1, c] * fx
        out[c] = a * (1 - fy) + b * fy


@njit(fastmath=True, cache=True)
def _globe(out, bg, C, r, u, f, foc, cx, cy, glob, t1, b1, t2, b2, t3, b3, shake_x, shake_y):
    H_, W_ = out.shape[0], out.shape[1]
    cc = C[0] ** 2 + C[1] ** 2 + C[2] ** 2 - 1.0
    col = np.empty(3)
    col2 = np.empty(3)
    deg = 180.0 / math.pi
    for y in range(H_):
        sy = cy - (y + shake_y)
        for x in range(W_):
            sx = x + shake_x - cx
            dx = f[0] * foc + r[0] * sx + u[0] * sy
            dy = f[1] * foc + r[1] * sx + u[1] * sy
            dz = f[2] * foc + r[2] * sx + u[2] * sy
            n = 1.0 / math.sqrt(dx * dx + dy * dy + dz * dz)
            dx *= n; dy *= n; dz *= n
            b = dx * C[0] + dy * C[1] + dz * C[2]
            disc = b * b - cc
            if disc <= 0 or b > 0:
                # cielo: halo de atmósfera según la altura a la que pasa el rayo
                alt = math.sqrt(max(cc + 1.0 - b * b, 0.0)) - 1.0
                g = math.exp(-alt / 0.018) if b < 0 else 0.0
                g2 = math.exp(-alt / 0.07) if b < 0 else 0.0
                out[y, x, 0] = min(255.0, bg[y, x, 0] + 90 * g + 14 * g2)
                out[y, x, 1] = min(255.0, bg[y, x, 1] + 150 * g + 34 * g2)
                out[y, x, 2] = min(255.0, bg[y, x, 2] + 235 * g + 80 * g2)
                continue
            s = -b - math.sqrt(disc)
            px = C[0] + dx * s; py = C[1] + dy * s; pz = C[2] + dz * s
            lat = math.asin(min(1.0, max(-1.0, pz))) * deg
            lon = math.atan2(py, px) * deg
            # borde suave entre la textura detallada y la global
            e = 1.5
            k = 0.0
            for tex, bb in ((t1, b1), (t2, b2), (t3, b3)):
                m = min(lon - bb[0], bb[1] - lon, lat - bb[2], bb[3] - lat)
                if m > 0.05:
                    _sample(tex, (lon - bb[0]) / (bb[1] - bb[0]) * tex.shape[1] - 0.5,
                            (bb[3] - lat) / (bb[3] - bb[2]) * tex.shape[0] - 0.5, col)
                    k = min(1.0, m / e)
                    break
            if k < 1.0:
                _sample(glob, (lon + 180) / 360 * glob.shape[1] - 0.5, (90 - lat) / 180 * glob.shape[0] - 0.5, col2)
                for c in range(3):
                    col[c] = col[c] * k + col2[c] * (1 - k) if k > 0 else col2[c]
            lum = (col[0] + col[1] + col[2]) / 3
            mu = -(dx * px + dy * py + dz * pz)          # 1 = de frente, 0 = horizonte
            sh = 0.72 + 0.28 * mu
            hz = (1 - mu) ** 3 * 0.75                     # bruma azul hacia el horizonte
            out[y, x, 0] = min(255.0, max(0.0, (lum + (col[0] - lum) * 1.15) * sh * (1 - hz) + 95 * hz))
            out[y, x, 1] = min(255.0, max(0.0, (lum + (col[1] - lum) * 1.15) * sh * (1 - hz) + 145 * hz))
            out[y, x, 2] = min(255.0, max(0.0, (lum + (col[2] - lum) * 1.15) * sh * (1 - hz) + 215 * hz))


GS = 0.8                                                  # el globo se calcula al 80 % y se amplía
_gw, _gh = int(W * GS), int(H * GS)
_BG = cv2.resize(np.clip(e3.BG * 0.6, 0, 255).astype(np.uint8), (_gw, _gh), interpolation=cv2.INTER_AREA).astype(np.float32)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_rr = np.hypot((_xx - W / 2) / (W / 2), (_yy - CY) / (H * 0.62))
_VG = (255 * (1 - 0.55 * np.clip((_rr - 0.55) / 0.9, 0, 1) ** 1.5)).astype(np.uint8)
VIGN = cv2.merge([_VG] * 3)
_T = [np.ascontiguousarray(r[0]) for r in e3.REGIONS]
_B = [np.array(r[1:], np.float64) for r in e3.REGIONS]
_GL = np.ascontiguousarray(e3.GLOBAL)


def globe6(cam):
    C, r, u, f = basis(cam)
    out = np.empty((_gh, _gw, 3), np.uint8)
    _globe(out, _BG, C, r, u, f, FOC * GS, W / 2 * GS, CY * GS, _GL, _T[0], _B[0], _T[1], _B[1], _T[2], _B[2], 0.0, 0.0)
    return cv2.multiply(cv2.resize(out, (W, H), interpolation=cv2.INTER_LINEAR), VIGN, scale=1 / 255)


# ---------------- países ----------------
_R3 = {}


def rings3(code):
    if code not in _R3:
        _R3[code] = [np.array(r, float) for r in e3.rings(code) if len(r) > 3]
    return _R3[code]


def country_polys(code, cam, r=1.0):
    out = []
    for ring in rings3(code):
        q, vis = proj_pts(xyz(ring[:, 0], ring[:, 1], r), cam)
        if vis.sum() < 3:
            continue
        q = q[vis]
        if q[:, 0].max() < -50 or q[:, 0].min() > W + 50 or q[:, 1].max() < -50 or q[:, 1].min() > H + 50:
            continue
        out.append(np.clip(q, -6000, 6000))
    return out


def fixp(q):
    return np.round(np.asarray(q) * 16).astype(np.int32)


def tint(img, codes, cam, color, alpha, line=2):
    """Tiñe un bloque de países conservando el relieve del satélite."""
    if alpha <= 0:
        return
    m = np.zeros((H, W), np.uint8)
    polys = [q for c in codes if c in e3.COUNTRIES for q in country_polys(c, cam)]
    for q in polys:
        cv2.fillPoly(m, [fixp(q)], 255, cv2.LINE_AA, 4)
    if not polys:
        return
    blend(img, color, cv2.convertScaleAbs(m, alpha=alpha))
    lay = np.zeros((H, W), np.uint8)
    cv2.polylines(lay, [fixp(q) for q in polys], True, 255, line, cv2.LINE_AA, 4)
    blend(img, tuple(min(255, c + 100) for c in color), cv2.convertScaleAbs(lay, alpha=min(1, alpha * 2)))


def blend(img, color, mask):
    """Pega un color plano (o una imagen) con máscara de 8 bits, solo en su recuadro."""
    x, y, w, h = cv2.boundingRect(mask)
    if w == 0:
        return
    s = np.s_[y:y + h, x:x + w]
    m = cv2.merge([mask[s]] * 3)
    src = color[s] if isinstance(color, np.ndarray) else np.full((h, w, 3), color, np.uint8)
    a = cv2.multiply(src, m, scale=1 / 255)
    b = cv2.multiply(img[s], cv2.bitwise_not(m), scale=1 / 255)
    img[s] = cv2.add(a, b)


@njit(fastmath=True, cache=True)
def _flagtex(out, base, mask, x0, y0, C, r, u, f, foc, cx, cy, rad, flag, bb):
    """Bandera pegada a la superficie del país (en longitud/latitud), con la luz del satélite."""
    deg = 180.0 / math.pi
    cc = C[0] ** 2 + C[1] ** 2 + C[2] ** 2 - rad * rad
    col = np.empty(3)
    for y in range(out.shape[0]):
        for x in range(out.shape[1]):
            if mask[y, x] == 0:
                continue
            sx = x + x0 - cx; sy = cy - (y + y0)
            dx = f[0] * foc + r[0] * sx + u[0] * sy
            dy = f[1] * foc + r[1] * sx + u[1] * sy
            dz = f[2] * foc + r[2] * sx + u[2] * sy
            n = 1.0 / math.sqrt(dx * dx + dy * dy + dz * dz)
            dx *= n; dy *= n; dz *= n
            b = dx * C[0] + dy * C[1] + dz * C[2]
            disc = b * b - cc
            s = -b - math.sqrt(max(disc, 0.0))
            pz = (C[2] + dz * s) / rad
            lat = math.asin(min(1.0, max(-1.0, pz))) * deg
            lon = math.atan2(C[1] + dy * s, C[0] + dx * s) * deg
            _sample(flag, (lon - bb[0]) / (bb[1] - bb[0]) * flag.shape[1], (bb[3] - lat) / (bb[3] - bb[2]) * flag.shape[0], col)
            l = (base[y, x, 0] * 1.0 + base[y, x, 1] + base[y, x, 2]) / 765.0
            k = 0.80 + 0.42 * l
            for c in range(3):
                out[y, x, c] = min(255.0, col[c] * k)


_FB = {}


def flag_box(code, fl):
    """Recuadro en grados donde se estira la bandera sin deformarla."""
    if (code, fl) not in _FB:
        main = max(rings3(code), key=lambda r: np.ptp(r[:, 0]) * np.ptp(r[:, 1]))
        lo0, la0 = main.min(0); lo1, la1 = main.max(0)
        c = math.cos(math.radians((la0 + la1) / 2))
        w, h = (lo1 - lo0) * c, la1 - la0
        im = np.ascontiguousarray(np.asarray(e3.flag(fl)))
        ar = im.shape[1] / im.shape[0]
        fw, fh = (w, w / ar) if w / h > ar else (h * ar, h)
        fw = max(w, fw / 1.7)                             # países altos: se estrecha un poco para que se reconozca
        mx, my = (lo0 + lo1) / 2, (la0 + la1) / 2
        _FB[(code, fl)] = im, np.array([mx - fw / c / 2, mx + fw / c / 2, my - fh / 2, my + fh / 2])
    return _FB[(code, fl)]


def country3d(img, code, fl, cam, k):
    """País protagonista: se levanta del mapa con su bandera, paredes oscuras y sombra."""
    if k <= 0:
        return
    s = 1.70158                                           # sube y se pasa un poco (muelle)
    kk = 1 + (s + 1) * (min(k, 1) - 1) ** 3 + s * (min(k, 1) - 1) ** 2
    rad = 1 + LIFT * max(0.02, kk)
    base = country_polys(code, cam, 1.0)
    top = country_polys(code, cam, rad)
    if not top:
        return
    sh = np.zeros((H // 4, W // 4), np.uint8)             # sombra
    for q in base:
        cv2.fillPoly(sh, [fixp((q + [16 * kk, 20 * kk]) / 4)], 255, cv2.LINE_AA, 4)
    sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 4), (W, H), interpolation=cv2.INTER_LINEAR)
    blend(img, (0, 0, 0), cv2.convertScaleAbs(sh, alpha=0.6 * min(1, k)))
    walls = np.zeros((H, W), np.uint8)
    for a, b in zip(base, top):
        if len(a) != len(b):
            continue
        a2, b2 = np.roll(a, -1, 0), np.roll(b, -1, 0)
        for quad in np.stack([a, a2, b2, b], 1):
            cv2.fillConvexPoly(walls, fixp(quad), 255, cv2.LINE_AA, 4)
    blend(img, (54, 58, 70), cv2.convertScaleAbs(walls, alpha=min(1, k * 2)))
    m = np.zeros((H, W), np.uint8)
    for q in top:
        cv2.fillPoly(m, [fixp(q)], 255, cv2.LINE_AA, 4)
    x, y, w, h = cv2.boundingRect(m)
    if w == 0:
        return
    im, bb = flag_box(code, fl)
    C, r, u, f = basis(cam)
    sub = np.zeros((h, w, 3), np.uint8)
    _flagtex(sub, np.ascontiguousarray(img[y:y + h, x:x + w]), np.ascontiguousarray(m[y:y + h, x:x + w]), x, y,
             C, r, u, f, FOC, W / 2, float(CY), rad, im, bb)
    lay = np.zeros_like(img)
    lay[y:y + h, x:x + w] = sub
    blend(img, lay, cv2.convertScaleAbs(m, alpha=min(1, k * 2.5)))
    ln = np.zeros((H, W), np.uint8)
    cv2.polylines(ln, [fixp(q) for q in top], True, 255, 3, cv2.LINE_AA, 4)
    blend(img, (255, 255, 255), cv2.convertScaleAbs(ln, alpha=min(1, k * 2)))


# ---------------- brillos ----------------
class Glow:
    """Capa de luz a un cuarto de tamaño: se difumina una vez y se suma a la imagen."""
    def __init__(self):
        self.a = np.zeros((H // 4, W // 4, 3), np.float32)
        self.used = False

    def line(self, pts, color, width):
        if len(pts) > 1:
            cv2.polylines(self.a, [fixp(np.asarray(pts) / 4)], False, color, max(1, int(width / 4)), cv2.LINE_AA, 4)
            self.used = True

    def dot(self, p, color, r):
        cv2.circle(self.a, (int(p[0] / 4 * 16), int(p[1] / 4 * 16)), max(16, int(r / 4 * 16)), color, -1, cv2.LINE_AA, 4)
        self.used = True

    def add(self, img):
        if self.used:
            g = cv2.GaussianBlur(self.a, (0, 0), 3) + 0.8 * cv2.GaussianBlur(self.a, (0, 0), 11)
            g = cv2.resize(np.clip(g, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
            cv2.add(img, g, dst=img)


def aline(img, pts, color, width):
    if len(pts) > 1:
        cv2.polylines(img, [fixp(pts)], False, color, width, cv2.LINE_AA, 4)


# ---------------- misiles e impactos ----------------
def slerp(a, b, u):
    pa, pb = xyz(*a), xyz(*b)
    w = math.acos(max(-1, min(1, float(pa @ pb))))
    u = np.asarray(u)[:, None]
    return (np.sin((1 - u) * w) * pa + np.sin(u * w) * pb) / math.sin(w), w


def missile6(img, glow, a, b, cam, t, dur):
    if t <= 0:
        return
    e = min(t / dur, 1) ** 1.25
    tail = max(0.0, (t - dur) / 0.7)                      # la estela se apaga tras el impacto
    if tail < 1:
        us = np.linspace(tail * 0.9, e, 48)
        P, w = slerp(a, b, us)
        P = P * (1 + 0.42 * w * 4 * us * (1 - us))[:, None]
        q, _ = proj_pts(P, cam)
        n = len(q)
        for i in range(0, n - 1, 3):                      # más fina y tenue hacia atrás
            f = (i + 2) / n * (1 - tail)
            aline(img, q[i:i + 4], (int(255 * f + 60 * (1 - f)), int(150 * f), int(90 * f)), 1 + int(5 * f))
            glow.line(q[i:i + 4], (255 * f, 70 * f, 30 * f), 4 + 14 * f)
        if t < dur:
            cv2.circle(img, (int(q[-1, 0] * 16), int(q[-1, 1] * 16)), 8 * 16, (255, 248, 225), -1, cv2.LINE_AA, 4)
            glow.dot(q[-1], (255, 170, 90), 22)


def impact6(img, glow, p, cam, t):
    """Destello y dos ondas que se abren pegadas al suelo (elipses por la perspectiva)."""
    if not 0 < t < 1.6:
        return
    c = np.array(project6(p[0], p[1], cam))
    fl = max(0.0, 1 - t / 0.35)
    if fl > 0:
        glow.dot(c, (255 * fl, 200 * fl, 130 * fl), 30 + 70 * (1 - fl))
    em = max(0.0, 1 - t / 1.6)
    glow.dot(c, (200 * em, 70 * em, 20 * em), 26)
    th = np.linspace(0, 2 * math.pi, 64)
    for d0 in (0.0, 0.28):
        tt = t - d0
        if tt <= 0:
            continue
        k = 1 - (1 - min(tt / 1.1, 1)) ** 3
        al = max(0.0, 1 - tt / 1.1)
        if al <= 0:
            continue
        r = 1500 / cam[2] * 3.6 * k
        q, _ = proj_pts(xyz(p[0] + r * np.cos(th) / math.cos(math.radians(p[1])), p[1] + r * np.sin(th), 1 + LIFT), cam)
        m = np.zeros((H, W), np.uint8)
        cv2.polylines(m, [fixp(q)], True, 255, 2 + int(7 * al), cv2.LINE_AA, 4)
        blend(img, (255, 214, 170), cv2.convertScaleAbs(m, alpha=al))
        glow.line(q, (230 * al, 90 * al, 30 * al), 14)


# ---------------- frontera común ----------------
_BO = {}


def border(a, b):
    """Tramo de frontera compartido por dos países, en orden."""
    if (a, b) not in _BO:
        other = {tuple(p) for r in e3.rings(b) for p in r}
        best = []
        for r in e3.rings(a):
            r = [tuple(p) for p in r[:-1]]
            on = [p in other for p in r]
            if not any(on) or all(on):
                continue
            i0 = next(i for i in range(len(r)) if on[i] and not on[i - 1])
            run = []
            for j in range(len(r)):
                if on[(i0 + j) % len(r)]:
                    run.append(r[(i0 + j) % len(r)])
                else:
                    best, run = max(best, run, key=len), []
            best = max(best, run, key=len)
        _BO[(a, b)] = np.array(best)
    return _BO[(a, b)]


def border6(img, glow, a, b, cam, t, dur):
    P = border(a, b)
    if t <= 0 or len(P) < 2:
        return
    q, _ = proj_pts(xyz(P[:, 0], P[:, 1], 1 + LIFT), cam)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    L = seg[-1] * ease(t / dur)
    n = max(2, int(np.searchsorted(seg, L)))
    pts = np.vstack([q[:n], [np.interp(L, seg, q[:, 0]), np.interp(L, seg, q[:, 1])]]) if n < len(q) else q
    pulse = 0.75 + 0.25 * math.sin(t * 6)
    glow.line(pts, (255 * pulse, 45 * pulse, 40 * pulse), 26)
    aline(img, pts, (255, 60, 55), 9)
    aline(img, pts, (255, 225, 215), 3)
    if t < dur:
        glow.dot(pts[-1], (255, 190, 150), 20)


# ---------------- rótulos (PIL) ----------------
def back(k):
    k = min(max(k, 0), 1) - 1
    return 1 + 2.7 * k ** 3 + 1.7 * k ** 2


def pin6(img, lon, lat, label, sub, cam, t):
    """Chincheta con mástil: el punto queda en el suelo y el rótulo arriba, sin tapar el sitio."""
    if t <= 0:
        return
    k = back(t / 0.4)
    q, vis = proj_pts(xyz(lon, lat, 1 + LIFT)[None], cam)
    if not vis[0]:
        return
    x, y = q[0]
    top = y - 118 * k
    d = ImageDraw.Draw(img)
    d.ellipse((x - 9, y - 6, x + 9, y + 6), fill=(255, 255, 255))
    d.line((x, y, x, top), fill=(255, 255, 255), width=4)
    if t < 0.12:
        return
    f = F(34, "Black")
    fs = F(23, "SemiBold")
    w = max(tw(d, label, f), tw(d, sub, fs) if sub else 0) + 40
    x0 = min(max(x - w / 2, 24), W - 24 - w)
    h = 54 + (32 if sub else 0)
    d.rounded_rectangle((x0, top - h, x0 + w, top), 12, fill=(12, 12, 14))
    d.rectangle((x0 + 12, top - 5, x0 + w - 12, top - 1), fill=RED)
    d.text((x0 + (w - tw(d, label, f)) / 2, top - h + 5), label, font=f, fill=(255, 255, 255))
    if sub:
        d.text((x0 + (w - tw(d, sub, fs)) / 2, top - h + 46), sub, font=fs, fill=(205, 205, 205))


def tag6(img, name, xy):
    d = ImageDraw.Draw(img)
    f = F(25, "Black")
    w = tw(d, name, f)
    x, y = xy
    d.rounded_rectangle((x - w / 2 - 14, y - 19, x + w / 2 + 14, y + 19), 8, fill=(12, 12, 14))
    d.text((x - w / 2, y - 16), name, font=f, fill=(255, 255, 255))


def count_text(big, k):
    """«1.340» o «76 M€» subiendo desde cero. No se animan años, ordinales ni cifras pequeñas
    (así nunca se ve un número de víctimas equivocado mientras sube)."""
    m = re.search(r"\d[\d.]*(?:,\d+)?", big)
    if not m or k >= 1 or "º" in big or "ª" in big or re.fullmatch(r"(19|20)\d\d", big.strip()):
        return big
    raw = m.group(0).rstrip(".")
    if big.strip() == raw and float(raw.replace(".", "").replace(",", ".")) < 1000:
        return big
    dec = len(raw.split(",")[1]) if "," in raw else 0
    v = float(raw.replace(".", "").replace(",", ".")) * k
    s = f"{v:,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", "." if "." in raw else "")
    return big[:m.start()] + s + big[m.start() + len(raw):]


def stat6(img, c, t, y0):
    """Tarjeta de dato: entra ya con la primera cifra subiendo (nunca vacía)."""
    if t <= 0:
        return
    k = back(t / 0.4)
    x0, x1 = 110, W - 110
    rows = c["rows"]
    h = 92 + 128 * len(rows) + 46
    y = int(y0 + (1 - k) * 90)
    lay = Image.new("RGBA", (W, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0 + 5, 12, x1 + 5, h + 12), 24, fill=(0, 0, 0, 110))
    d.rounded_rectangle((x0, 0, x1, h), 24, fill=(16, 17, 22, 246))
    d.rounded_rectangle((x0 + 30, 30, x0 + 38, 64), 4, fill=RED)
    d.text((x0 + 54, 28), c["title"].upper(), font=F(30, "Black"), fill=(255, 255, 255))
    ry = 88
    for i, (big, label) in enumerate(rows):
        kk = min(1, max(0, (t - 0.05 - i * 0.45) / 0.9))
        if kk > 0:
            kk = 1 - (1 - kk) ** 3
            f = F(92, "Black")
            fin = tw(d, big, f)
            d.text((x0 + 34, ry), count_text(big, kk), font=f, fill=(255, 255, 255))
            a = int(255 * min(1, kk * 2))
            d.text((x0 + 58 + fin, ry + 44), label, font=F(34, "SemiBold"), fill=(200, 204, 214, a))
            d.rounded_rectangle((x0 + 36, ry + 108, x0 + 36 + max(8, (x1 - x0 - 72) * kk), ry + 113), 2, fill=RED)
        ry += 128
    d.text((x0 + 36, ry + 6), c.get("note", ""), font=F(22, "Medium"), fill=(140, 145, 158))
    img.paste(lay, (0, y), lay)


e3.stat_card = lambda img, c, t, y0=1150: stat6(img, c, t, y0)

_WORDS = {}                                              # texto -> inicio real de cada palabra


def caption6(img, text, keys, t, dur, y=236):
    words, st = e3.word_starts(text, dur)
    st = _WORDS.get(text, st)
    if not words:
        return
    i = max([k for k in range(len(words)) if st[k] <= t + 0.03] or [0])
    groups, cur = [], []                                  # corta en 3-4 palabras y respeta la puntuación
    for k, w in enumerate(words):
        cur.append(k)
        if len(cur) == 4 or w[-1] in ".:;?!" or (w[-1] == "," and len(cur) > 1):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    g = next(gr for gr in groups if i in gr)
    d = ImageDraw.Draw(img)
    fs = 72
    line = " ".join(words[k] for k in g)
    while fs > 40 and tw(d, line, F(fs, "Black")) > W - 130:
        fs -= 3
    f = F(fs, "Black")
    x = (W - tw(d, line, f)) / 2
    for k in g:
        w = words[k]
        ww = tw(d, w, f)
        key = w.strip(".,:;¿?¡!«»") in keys or w in keys
        if k <= i:
            p = 1 + 0.07 * max(0, 1 - (t - st[k]) / 0.16)     # la palabra dicha da un golpe
            fk = F(int(fs * p), "Black") if p > 1.01 else f
            xx = x + (ww - tw(d, w, fk)) / 2
            d.text((xx, y - (fk.size - fs) * 0.6), w, font=fk, fill=RED if key else (255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
        else:
            d.text((x, y), w, font=f, fill=(165, 168, 176), stroke_width=6, stroke_fill=(0, 0, 0))
        x += ww + tw(d, " ", f)


# las piezas de v3-v5 que se reutilizan pasan a usar esta cámara
e3.project = e4.project = e5.project5 = project6
e4.unproject = unproject6


# ---------------- vídeo v6 ----------------
def mixcam(a, b, k):
    dl = ((b[0] - a[0] + 180) % 360) - 180
    dh = ((b[4] - a[4] + 180) % 360) - 180
    return (a[0] + dl * k, a[1] + (b[1] - a[1]) * k, math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * k),
            a[3] + (b[3] - a[3]) * k, a[4] + dh * k)


class Video6(e5.Video5):
    def __init__(self, path):
        super().__init__(path)
        wp = os.path.join(self.dir, "words.json")
        if os.path.exists(wp):
            for lid, st in json.load(open(wp)).items():
                l = self.lines.get(lid)
                if l:
                    cap = l.get("caption", l["text"])
                    if len(st) == len(cap.split()):
                        _WORDS[cap] = st

    def base_cam(self, s):
        c = list(s["cam"])
        return tuple(c + [PITCH, HEAD][len(c) - 3:]) if len(c) < 5 else tuple(c)

    def drift(self, c, dt):
        """Movimiento continuo: la cámara nunca se para del todo."""
        return (c[0], c[1], c[2] * (1 + 0.018 * dt), c[3] + 0.5 * dt, c[4] + 1.1 * dt)

    def drift_end(self, i):
        return self.cam(self.spec["stories"][i]["t1"] - 1e-3) if self.spec["stories"][i].get("t1") else self.base_cam(self.spec["stories"][i])

    def schedule(self, s):
        """Como v5, pero un dato que va antes del titular se retira cuando este entra (sin saltos)."""
        if "_s6" not in s:
            out = [list(x) for x in super().schedule(s)]
            news = [self.at(s, cd["at"]) - 0.2 for cd in s.get("elements", {}).get("cards", []) if cd["type"] == "news"]
            for i, (a, b, it) in enumerate(out):
                cut = next((n for n in news if a + 1 < n < b), None)
                if cut and "stat" in it:
                    if i + 1 < len(out) and out[i + 1][0] - b < 0.05:
                        out[i + 1][0] = cut + 0.3
                    out[i][1] = cut
            t0 = s["t0"] + s.get("media_at", 0)
            s["_s6"] = [(max(a, t0), b, it) for a, b, it in out if b > t0]
        return s["_s6"]

    def keys(self):
        """Todos los movimientos del vídeo: (inicio, duración, cámara de llegada)."""
        if not hasattr(self, "_keys"):
            ks = []
            for i, s in enumerate(self.spec["stories"]):
                ks.append((s["t0"] - (0.25 if i else 0), s.get("fly", 1.5) if i else 0, self.base_cam(s), True))
                for sh in s.get("shots", []):
                    c = tuple(sh["cam"])
                    ks.append((self.at(s, sh["at"]), sh.get("dur", 1.5), c, False))
            self._keys = sorted(ks, key=lambda x: x[0])
        return self._keys

    def cam(self, t):
        cur = self.spec.get("start_cam", (10, 25, 620, 0, -25))
        t_arr = -1.0
        for i, (a, dur, c, far) in enumerate(self.keys()):
            if t < a and i:
                break
            src = tuple(cur) if i == 0 else self.drift(cur, a - t_arr)
            if i == 0:
                dur = self.spec.get("start_dur", 2.0)
            k = (t - a) / dur if dur else 1
            if k < 1:
                e = 1 - (1 - max(k, 0)) ** 3 if i == 0 else ease(max(k, 0))
                m = mixcam(src, c, e)
                if far and i:                             # entre noticias: se aleja y endereza a medio camino
                    dist = math.hypot(((c[0] - src[0] + 180) % 360) - 180, c[1] - src[1])
                    b = math.sin(math.pi * e)
                    m = (m[0], m[1], m[2] * (1 - min(0.6, dist / 45) * b), m[3] * (1 - 0.6 * b), m[4])
                return m
            cur, t_arr = c, a + dur
        return self.drift(cur, max(0, t - t_arr))

    def impacts(self):
        return [self.at(s, m["at"]) + m.get("dur", 1.2) for s in self.spec["stories"] for m in s.get("elements", {}).get("missiles", [])]

    def frame(self, t):
        st = self.spec["stories"]
        c = self.cam(min(t, self.voice_end - 0.02))
        a = globe6(c)
        if t >= self.voice_end:
            img = Image.fromarray(a)
            e5.end_card(img, t - self.voice_end)
            e3.brand(img, "")
            return img
        s = next((x for x in st if x["t0"] <= t < x["t1"]), st[-1])
        tl = t - s["t0"]
        el = s.get("elements", {})
        heroes = [cc for cc in el.get("countries", []) if cc.get("flag") and not cc.get("tint")]
        codes = [cc["code"] for cc in heroes]
        glow = Glow()
        if s.get("bloc", True) and any(cc.get("code") == "RU" for cc in el.get("countries", [])):
            kb = min(1, tl / 0.5) if s is not st[0] else 1
            tint(a, [x for x in e5.NATO if x not in codes], c, e5.BLUE, 0.36 * kb)
            tint(a, e5.RUSSIA, c, e5.REDT, 0.46 * kb)
        for cc in heroes:
            country3d(a, cc["code"], cc["flag"], c, (t - self.at(s, cc.get("at", 0.6))) / 0.55)
        for b in el.get("borders", []):
            border6(a, glow, b["a"], b["b"], c, t - self.at(s, b["at"]), b.get("dur", 2.0))
        shake = 0.0
        for m in el.get("missiles", []):
            tm, du = t - self.at(s, m["at"]), m.get("dur", 1.2)
            missile6(a, glow, m["from"], m["to"], c, tm, du)
            impact6(a, glow, m["to"], c, tm - du)
            if 0 < tm - du < 0.45:
                shake = max(shake, 1 - (tm - du) / 0.45)
        glow.add(a)
        if shake > 0:                                     # solo tiembla el mapa, el texto se lee igual
            M = np.float32([[1.02, 0, -W * 0.01 + 13 * shake * math.sin(t * 95)], [0, 1.02, -H * 0.01 + 11 * shake * math.cos(t * 83)]])
            a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        img = Image.fromarray(a)
        for ar in el.get("arcs", []):
            e4.arc4(img, ar["from"], ar["to"], c, t - self.at(s, ar.get("at", 0.3)), ar.get("dur", 1.2), ar.get("lift", 0.22))
        for dr in el.get("drones", []):
            e3.drones(img, dr["from"], dr["to"], c, t - self.at(s, dr["at"]))
        pins = [(p, project6(p["lon"], p["lat"], c)) for p in el.get("pins", [])]
        for cc in heroes:
            if t - self.at(s, cc.get("at", 0.6)) > 0.35 and s.get("labels", True):
                x, y = project6(*cc.get("label_at", e4.centre_of(cc["code"])), c)
                for _, (px, py) in pins:                  # si cae sobre una chincheta, baja
                    if abs(px - x) < 190 and -150 < y - py < 46:
                        y = py + 56
                if 60 < x < W - 60 and 330 < y < e5.HEAD_Y - 30:
                    tag6(img, e5.NAMES.get(cc["code"], cc["code"]), (x, y))
        for p, _ in pins:
            pin6(img, p["lon"], p["lat"], p["label"], p.get("sub"), c, t - self.at(s, p.get("at", 0.9)))
        news = [cd for cd in el.get("cards", []) if cd["type"] == "news"]
        cur = None
        for cd in news:
            if t >= self.at(s, cd["at"]) - 0.2:
                cur = cd
        y_media = e5.HEAD_Y + 40
        if cur is not None and t - self.at(s, cur["at"]) + 0.2 > 0.07:
            rl = cur.get("reads")
            y_media = max(e5.HEAD_Y + 260, e5.headline_card(
                img, cur, t - self.at(s, cur["at"]) + 0.2, t - self.lines[rl]["_t"] if rl else 0,
                self.lines[rl]["_d"] if rl else 0, out_t=t - (s["t1"] - 0.25)) + 26)
        for x0, x1, it in self.schedule(s):
            if x0 <= t < x1:
                e5.media_item(img, it, t - x0, y_media)
        cover_on = t < self.cover_until and self.spec.get("cover", True)
        if cover_on:
            e4.cover(img, t, self.cover_until, self.spec.get("cover_text"))
        for lid, ts, du in s["timed"]:
            l = self.lines[lid]
            if 0 <= t - ts <= du + e3.GAP and not l.get("nocap") and not cover_on:
                caption6(img, l.get("caption", l["text"]), set(l.get("keys", [])), t - ts, du)
        e3.brand(img, "")
        ImageDraw.Draw(img).text((54, 162), e5.HANDLE, font=F(32, "Bold"), fill=(240, 240, 240), stroke_width=2, stroke_fill=(0, 0, 0))
        return img

    # ---- sonido ----
    def audio(self):
        import soundfile as sf
        super().audio()                                   # voz + música de siempre
        p = os.path.join(self.dir, "mix.wav")
        mix, SR = sf.read(p, dtype="float32")
        rng = np.random.default_rng(5)
        fx = np.zeros_like(mix)

        def put(t0, x, g, pan=0.0):
            i = int(max(t0, 0) * SR)
            x = x[:max(0, len(fx) - i)]
            fx[i:i + len(x), 0] += x * g * (1 - max(0, pan))
            fx[i:i + len(x), 1] += x * g * (1 + min(0, pan))

        def noise(dur, f0, f1, shape):
            """Ruido filtrado cuya frecuencia se desliza de f0 a f1."""
            n = int(dur * SR)
            w, y, lo = rng.normal(0, 1, n), np.zeros(n), 0.0
            k = 1 - np.exp(-2 * np.pi * np.geomspace(f0, f1, n) / SR)
            for j in range(n):
                lo += k[j] * (w[j] - lo)
                y[j] = lo
            y *= shape(np.linspace(0, 1, n))
            return y / (np.abs(y).max() + 1e-9)

        def boom():
            n = int(1.5 * SR)
            tt = np.arange(n) / SR
            low = np.sin(2 * np.pi * np.cumsum(34 + 60 * np.exp(-tt * 9)) / SR) * np.exp(-tt * 3.2)
            return low + 0.5 * noise(1.5, 2600, 110, lambda u: np.exp(-u * 7))

        def tick(f=1900):
            tt = np.arange(int(0.05 * SR)) / SR
            return np.sin(2 * np.pi * f * tt) * np.exp(-tt * 95)

        for i, (a, dur, _, far) in enumerate(self.keys()):
            put(a, noise(max(dur, 1.0), 250, 2400, lambda u: np.sin(np.pi * u) ** 2), 0.16 if far else 0.09)
        for s in self.spec["stories"]:
            for m in s.get("elements", {}).get("missiles", []):
                a, du = self.at(s, m["at"]), m.get("dur", 1.2)
                put(a, noise(du, 500, 4200, lambda u: u ** 1.6), 0.12, 0.4)
                put(a + du, boom(), 0.34)
            for cd in s.get("elements", {}).get("cards", []):
                put(self.at(s, cd["at"]), tick(1300), 0.12)
                if cd["type"] == "stat":
                    for r in range(len(cd["rows"])):
                        for j in range(9):                # tictac mientras sube la cifra
                            put(self.at(s, cd["at"]) + r * 0.45 + 0.9 * (j / 9) ** 1.8, tick(2100 + 60 * j), 0.05)
        mix = mix + fx
        mix *= 0.9 / np.abs(mix).max()
        sf.write(p, mix, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000",
                        os.path.join(self.dir, "mix_norm.wav")], check=True)


if __name__ == "__main__":
    v = Video6(sys.argv[1])
    cmd = sys.argv[2]
    if cmd == "lines":
        for lid, l in v.lines.items():
            print(json.dumps({"id": lid, "text": l.get("say", l["text"])}, ensure_ascii=False))
    elif cmd == "audio":
        v.tts(); v.audio(); print(v.name, "total", round(v.total, 2))
        for s in v.spec["stories"]:
            print(" ", s.get("id", ""), round(s["t0"], 2), round(s["t1"], 2))
    elif cmd == "still":
        ims = [v.frame(float(x)).resize((540, 960)) for x in sys.argv[3:]]
        c = Image.new("RGB", (540 * len(ims), 960))
        for i, im in enumerate(ims):
            c.paste(im, (i * 540, 0))
        c.save(os.path.join(v.dir, "contact.jpg"), quality=88)
        print(os.path.join(v.dir, "contact.jpg"))
    elif cmd == "sheet":
        print(*v.sheet(int(sys.argv[3]) if len(sys.argv) > 3 else 12))
    elif cmd == "check":
        pr = v.check()
        print("\n".join(pr) if pr else "OK: sin problemas")
    elif cmd == "post":
        print(v.post())
    elif cmd == "part":
        v.render_part(int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "final":
        print(v.final(int(sys.argv[3])))
