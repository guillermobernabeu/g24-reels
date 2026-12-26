"""Ayudas cortas para escribir guiones de historia con muñecos (g24v7). Se importa desde guiones/extra_*.py."""


def title(h, note, date=""):
    return {"type": "news", "outlet": "G24 explica", "date": date, "headline": h, "note5": note}


def L(text, keys=(), caption=None, card=None):
    d = {"text": text, "keys": list(keys)}
    if caption:
        d["caption"] = caption
    if card:
        d["card"] = card
    return d


def at(line, word=None, off=0.0):
    assert word is None or isinstance(word, str), "at() va dentro de sc(...): sc(escena, rótulo, at(línea), ...)"
    r = {"line": line, "off": off}
    if word:
        r["word"] = word
    return r


def sc(scene, label, t=None, **k):
    d = {"scene": scene, "label": label, "src": "ANIMACIÓN G24", **k}
    if t:
        d["at"] = t
    return d


def im(f, label, src="WIKIMEDIA COMMONS", t=None):
    d = {"image": f"media/extra/{f}", "label": label, "src": src}
    if t:
        d["at"] = t
    return d


def clip(f, ss, label, src, t=None):
    d = {"clip": f"media/clips/{f}", "ss": ss, "label": label, "src": src}
    if t:
        d["at"] = t
    return d


def who(w, t, name, role, side="der", gest="explica", until=None, **k):
    d = {"who": w, "at": t, "side": side, "gest": gest, "name": name, "role": role, **k}
    if until:
        d["until"] = until
    return d


def pin(p, label, t=0.1, sub=None):
    d = {"lon": p[0], "lat": p[1], "label": label, "at": t}
    if sub:
        d["sub"] = sub
    return d


# cam = [lon, lat, zoom]: el zoom es el radio de la Tierra en píxeles, así que MÁS número = MÁS cerca (España entera ~3400, Europa ~1700, un país pequeño ~6000)
def story(sid, place, cam, countries, pins, media, lines, cast=(), drift=(0, 0, 1.08), **k):
    return {"id": sid, "place": place, "cam": cam, "drift": list(drift), "countries": countries, "pins": pins, "media": media, "cast": list(cast), "lines": lines, **k}
