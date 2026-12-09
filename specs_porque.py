"""Serie «¿Por qué quieren…?» (temas nicho de G24). Guiones del 9-12-2026, datos comprobados ese día.

Fotos: media/porque/<gl|ar|cn>/NN.* (las que no existan se quitan solas).
Fichas de líder: foto automática en media/people/<nombre>.jpg si existe.
"""
import json, glob

WHITE, RED, GREY = (255, 255, 255), (235, 52, 52), (225, 225, 225)
TV, PAPER, AG = "tv", "paper", "agency"
EXPANSION = dict(kind=PAPER, outlet="Expansión", color=(200, 16, 46))
ALJAZEERA = dict(kind=TV, outlet="Al Jazeera", color=(200, 140, 20))
GCAPTAIN = dict(kind=PAPER, outlet="gCaptain", color=(0, 70, 140))
REUTERS = dict(kind=AG, outlet="Reuters", color=(255, 128, 0))
NASA = "Foto: NASA"


def ph(folder, n, at, label=None, credit="Foto: cedida", **kw):
    f = sorted(glob.glob(f"media/porque/{folder}/{n:02d}.*"))
    if not f:
        return None
    d = dict(type="photo", at=at, image=f[0], credit=credit, **kw)
    if label:
        d["label"] = label
    return d


def cards(*cs):
    return [c for c in cs if c]


def L(id, text, caption=None, keys=(), say=None, nocap=False):
    d = dict(id=id, text=text, keys=list(keys))
    if caption: d["caption"] = caption
    if say: d["say"] = say
    if nocap: d["nocap"] = True
    return d


def news(at, reads, headline, date, src, note=None, keys=(), **kw):
    d = dict(type="news", at=at, reads=reads, headline=headline, date=date, keys=list(keys), **src)
    d["note"] = note or f"Titular traducido · fuente: {src['outlet']}"
    d.update(kw)
    return d


def at(line, off=0.0):
    return {"line": line, "off": off}


def outro(teaser, sub="Serie: ¿Por qué quieren…?"):
    return dict(id="outro", cam=[10, 40, 900], lead=0.3, tail=1.0,
                title=[["SÍGUEME", 130, WHITE], ["@geo24news", 64, RED], [sub, 44, GREY]],
                lines=[L("outro", f"Sígueme en G24 News. {teaser}", say=f"Sígueme en Ge veinticuatro News. {teaser}", nocap=True)])


SUB = "¿Por qué quieren…?"

# ─────────────────────────── 1 · GROENLANDIA ───────────────────────────
GL = dict(name="porque_01_groenlandia", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[-42, 70, 900], drift=[40, 6, 2.6], lead=0.05, tail=0.0, title_until=2.2,
         title=[["¿POR QUÉ", 90, WHITE], ["TRUMP QUIERE", 84, WHITE], ["GROENLANDIA?", 118, RED]],
         lines=[L("intro", "¿Por qué Trump quiere Groenlandia, la isla más grande del mundo? Tres razones.",
                  "¿Por qué Trump quiere Groenlandia? 3 razones.", ["Groenlandia?", "3", "razones."])]),

    dict(id="sitio", cam=[-45, 68, 1900], lines=[
        L("g1", "Razón uno: el sitio. Groenlandia está justo entre Estados Unidos y Rusia.",
          "Razón 1: el sitio. Groenlandia está justo entre EE. UU. y Rusia.", ["sitio.", "EE.", "UU.", "Rusia."]),
        L("g2", "Por encima pasa el camino más corto de un misil ruso hacia Estados Unidos.",
          "Por encima pasa el camino más corto de un misil ruso hacia EE. UU.", ["más", "corto", "misil"]),
        L("g3", "Por eso Estados Unidos ya tiene allí una base militar: Pituffik.",
          "Por eso EE. UU. ya tiene allí una base militar: Pituffik.", ["base", "militar:", "Pituffik."])],
        elements=dict(pill="GROENLANDIA",
                      countries=[dict(code="GL", at=0.8)],
                      flags=[dict(code="us", xy=[80, 640], at=at("g1", 1.0)), dict(code="gl", xy=[80, 760], at=0.8)],
                      frontlines=[dict(pts=[[55, 70], [20, 80], [-20, 83], [-68.7, 76.5], [-90, 62]],
                                       at=at("g2", 0.3), dur=1.8, color=[255, 255, 255])],
                      pins=[dict(lon=-68.7, lat=76.53, label="PITUFFIK", sub="base de EE. UU.", at=at("g3", 0.3))],
                      cards=cards(ph("gl", 2, at("g1", 0.3), "Bahía junto a la base de Pituffik", NASA),
                                  ph("gl", 1, at("g3", 0.2), "Avión en la base de Pituffik", NASA)))),

    dict(id="bajo", cam=[-46, 63, 3400], lines=[
        L("m1", "Razón dos: lo que hay debajo. Bajo el hielo hay tierras raras.",
          "Razón 2: lo que hay debajo. Bajo el hielo hay tierras raras.", ["debajo.", "tierras", "raras."]),
        L("m2", "Son los metales de los móviles, los coches eléctricos y los misiles.", keys=["móviles,", "coches", "misiles."]),
        L("m3", "Y hoy casi todo su refinado lo controla China.", keys=["casi", "todo", "China."])],
        elements=dict(pill="GROENLANDIA · MINERALES",
                      countries=[dict(code="GL", at=0.6)],
                      pins=[dict(lon=-45.9, lat=60.97, label="TIERRAS RARAS", sub="sur de Groenlandia", at=at("m1", 1.2))],
                      flags=[dict(code="cn", xy=[80, 640], at=at("m3", 0.3))],
                      cards=cards(ph("gl", 3, at("m1", 0.2), "El hielo de Groenlandia, desde el aire", NASA),
                                  ph("gl", 5, at("m2", 0.0), "Montañas ricas en minerales"),
                                  ph("gl", 4, at("m3", 0.2), "Bayan Obo (China): la mayor mina de tierras raras", "Imagen: NASA")))),

    dict(id="acuerdo", cam=[-25, 64, 1700], lines=[
        L("a1", "Razón tres: que China y Rusia no lleguen antes.",
          "Razón 3: que China y Rusia no lleguen antes.", ["China", "Rusia", "antes."]),
        L("a2", "En septiembre, Trump anunció un acuerdo con Dinamarca y Groenlandia.", nocap=True),
        L("a3", "Pero Dinamarca insiste en que la isla sigue siendo suya.", keys=["sigue", "siendo", "suya."])],
        elements=dict(pill="DINAMARCA · GROENLANDIA",
                      countries=[dict(code="GL", at=0.6), dict(code="DK", at=at("a2", 0.4))],
                      flags=[dict(code="dk", xy=[80, 640], at=at("a2", 0.4))],
                      pins=[dict(lon=-51.7, lat=64.18, label="NUUK", sub="capital", at=at("a1", 0.6))],
                      people=[dict(name="Donald Trump", role="Presidente de EE. UU.", xy=[560, 800], at=at("a2", 0.1)),
                              dict(name="Mette Frederiksen", role="Primera ministra de Dinamarca", at=at("a3", 0.1))],
                      cards=cards(ph("gl", 6, at("a1", 0.3), "Nuuk, la capital de Groenlandia"),
                                  news(at("a2", -0.2), "a2",
                                       "Trump anuncia acuerdo por Groenlandia: «otorga a Estados Unidos el control permanente sobre la seguridad»",
                                       "18 SEP 2026", EXPANSION, note="Titular · fuente: Expansión", keys=["control", "permanente"])))),

    outro("En el próximo vídeo: por qué todos quieren el Ártico."),
])

# ─────────────────────────── 2 · EL ÁRTICO ───────────────────────────
ROUTE = [[121.5, 29.9], [135, 38], [150, 48], [170, 62], [-169, 66], [178, 71], [160, 73], [140, 76], [110, 78],
         [80, 76], [60, 74], [35, 70.5], [15, 70], [5, 62], [4.4, 51.9]]
AR = dict(name="porque_02_artico", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[40, 82, 1000], drift=[60, 2, 2.4], lead=0.05, tail=0.0, title_until=2.2,
         title=[["¿POR QUÉ TODOS", 80, WHITE], ["QUIEREN", 84, WHITE], ["EL ÁRTICO?", 136, RED]],
         lines=[L("intro", "El hielo del Ártico se derrite, y ahora todos lo quieren. ¿Por qué?",
                  keys=["derrite,", "todos", "¿Por", "qué?"])]),

    dict(id="atajo", cam=[95, 70, 1250], lines=[
        L("r1", "Porque se abre un atajo: un camino por mar de China a Europa, por encima de Rusia.",
          keys=["atajo:", "China", "Europa,"]),
        L("r2", "En agosto, un barco chino hizo la ruta en unos veinte días: la mitad de lo normal.", nocap=True),
        L("r3", "Y así se libra de Ormuz y del mar Rojo.", keys=["Ormuz", "Rojo."])],
        elements=dict(pill="RUTA DEL ÁRTICO",
                      countries=[dict(code="CN", at=0.7)],
                      flags=[dict(code="cn", xy=[80, 640], at=0.7), dict(code="ru", xy=[80, 760], at=1.0)],
                      frontlines=[dict(pts=ROUTE, at=at("r1", 0.6), dur=2.4, color=[255, 255, 255])],
                      pins=[dict(lon=121.5, lat=29.9, label="NINGBO", sub="China", at=at("r1", 0.8)),
                            dict(lon=4.4, lat=51.9, label="ROTTERDAM", sub="Europa", at=at("r1", 2.2))],
                      cards=cards(ph("ar", 1, at("r1", 0.2), "El hielo del Ártico, visto desde el espacio", NASA),
                                  news(at("r2", -0.2), "r2", "¿Puede la nueva ruta del Ártico de China sustituir a los pasos de Oriente Medio?",
                                       "17 AGO 2026", ALJAZEERA, keys=["ruta", "del", "Ártico"]),
                                  ph("ar", 5, at("r3", 0.0), "El «Dubai Tower», el barco chino del Ártico")))),

    dict(id="rusia", cam=[90, 72, 2200], lines=[
        L("u1", "Pero el camino pasa por la costa de Rusia, y Rusia cobra por usarlo.", keys=["Rusia,", "cobra"]),
        L("u2", "Este año ha batido su récord: más de cuarenta millones de toneladas.",
          "Este año ha batido su récord: más de 40 millones de toneladas.", ["récord:", "40", "millones"]),
        L("u3", "Y quiere abrirlo todo el año a partir de dos mil veintisiete.",
          "Y quiere abrirlo todo el año a partir de 2027.", ["todo", "el", "año", "2027."])],
        elements=dict(pill="RUSIA · RUTA DEL NORTE",
                      countries=[dict(code="RU", at=0.7)],
                      flags=[dict(code="ru", xy=[80, 640], at=0.7)],
                      frontlines=[dict(pts=ROUTE[5:12], at=0.5, dur=1.6, color=[255, 40, 40])],
                      cards=cards(ph("ar", 6, at("u1", 0.2), "El rompehielos nuclear ruso «Arktika»"),
                                  dict(type="stat", at=at("u2", 0.0), title="La ruta rusa del Ártico",
                                       rows=[["+40 M", "toneladas en 2026, récord"], ["2027", "abierta todo el año"]],
                                       note="Fuente: gCaptain (23 y 16 nov 2026)"),
                                  news(at("u3", 0.2), "u3", "Rusia empezará a navegar la ruta del Ártico todo el año a principios de 2027",
                                       "16 NOV 2026", GCAPTAIN, keys=["todo", "el", "año"])))),

    dict(id="eeuu", cam=[-110, 68, 1600], lines=[
        L("e1", "¿Y Estados Unidos? Va por detrás.", "¿Y EE. UU.? Va por detrás.", ["EE.", "UU.?", "detrás."]),
        L("e2", "Solo toca el Ártico por Alaska. Por eso Trump quiere Groenlandia: para no quedarse fuera.",
          keys=["Alaska.", "Groenlandia:", "fuera."])],
        elements=dict(pill="ESTADOS UNIDOS",
                      countries=[dict(code="US", at=0.7), dict(code="GL", at=at("e2", 1.6))],
                      flags=[dict(code="us", xy=[80, 640], at=0.7)],
                      pins=[dict(lon=-168.9, lat=65.8, label="ESTRECHO DE BERING", at=at("e2", 0.2))],
                      cards=cards(ph("ar", 2, at("e1", 0.1), "Rompehielos de EE. UU. en el Ártico", NASA)))),

    outro("En el próximo vídeo: por qué China fabrica islas en el mar."),
])

# ─────────────────────────── 3 · ISLAS DE CHINA ───────────────────────────
CN = dict(name="porque_03_islas_china", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[114, 16, 900], drift=[-6, -2, 2.8], lead=0.05, tail=0.0, title_until=2.2,
         title=[["CHINA", 120, WHITE], ["FABRICA", 100, WHITE], ["ISLAS", 190, RED]],
         lines=[L("intro", "China está fabricando islas en mitad del mar. ¿Por qué?",
                  keys=["fabricando", "islas", "¿Por", "qué?"])]),

    dict(id="como", cam=[111.8, 16.6, 1800], lines=[
        L("c1", "Echa arena sobre arrecifes de coral hasta que salen del agua.", keys=["arena", "coral"]),
        L("c2", "Este año ha terminado la primera parte de la que puede ser la isla más grande de la zona.", nocap=True),
        L("c3", "Mide casi seis kilómetros, con una recta de más de tres que podría ser una pista para aviones.",
          "Mide casi 6 km, con una recta de más de 3 que podría ser una pista para aviones.", ["6", "km,", "pista", "aviones."])],
        elements=dict(pill="ISLAS PARACEL",
                      countries=[dict(code="CN", tint=[140, 0, 0], at=0.6), dict(code="VN", flag="vn", at=1.0)],
                      pins=[dict(lon=111.6, lat=16.47, label="ARRECIFE ANTELOPE", sub="isla nueva", at=at("c1", 0.8))],
                      cards=cards(ph("cn", 5, at("c1", 0.1), "Dragas chinas echando arena (arrecife Subi)", "Imagen: Victor Robert Lee · Airbus"),
                                  ph("cn", 2, at("c1", 1.6), "Antelope: de arrecife a isla en 6 meses", "Imagen: Planet Labs · BBC", focus_y=0.3),
                                  news(at("c2", -0.2), "c2", "China completa la primera fase de obras en un arrecife disputado del mar de China Meridional, según imágenes",
                                       "19 AGO 2026", REUTERS, keys=["primera", "fase"]),
                                  ph("cn", 3, at("c3", 0.2), "Obras en Antelope, febrero de 2026", "Imagen: Vantor · Open Source Centre")))),

    dict(id="paraque", cam=[113.5, 12, 4800], lines=[
        L("p1", "¿Para qué? Por este mar pasa una gran parte del comercio del mundo.", keys=["¿Para", "qué?", "comercio"]),
        L("p2", "En sus aguas hay pesca, y debajo, petróleo y gas.", keys=["pesca,", "petróleo", "gas."]),
        L("p3", "Con islas, pistas y bases, China puede vigilarlo todo.", keys=["bases,", "vigilarlo", "todo."])],
        elements=dict(pill="MAR DE CHINA MERIDIONAL", tankers=True,
                      countries=[dict(code="CN", flag="cn", at=0.6)],
                      pins=[dict(lon=112.89, lat=9.55, label="FIERY CROSS", sub="pista de 3 km", at=at("p3", 0.2)),
                            dict(lon=111.6, lat=16.47, label="ANTELOPE", at=at("p3", 0.6))],
                      cards=cards(ph("cn", 1, at("p2", 0.0), "Luces de barcos de pesca, desde el espacio", "Foto: NASA (ISS)"),
                                  ph("cn", 4, at("p3", 0.2), "Fiery Cross: una isla con pista y puerto", "Imagen: CSIS AMTI", focus_y=0.5)))),

    dict(id="pelea", cam=[114, 13, 5200], lines=[
        L("q1", "Pero Vietnam y Filipinas también dicen que esas aguas son suyas.", keys=["Vietnam", "Filipinas", "suyas."]),
        L("q2", "Y la ley del mar no da aguas propias a una isla hecha a mano.", keys=["ley", "del", "mar", "mano."]),
        L("q3", "China dice que la isla será para uso civil: el tiempo, la pesca y la ciencia.",
          keys=["uso", "civil:"])],
        elements=dict(pill="AGUAS EN DISPUTA",
                      countries=[dict(code="VN", flag="vn", at=0.6), dict(code="PH", flag="ph", at=0.9),
                                 dict(code="CN", tint=[140, 0, 0], outline=False, at=at("q3", 0.0))],
                      flags=[dict(code="vn", xy=[80, 640], at=0.6), dict(code="ph", xy=[80, 760], at=0.9)],
                      cards=cards(ph("cn", 6, at("q2", 0.0), "Antes y después: un arrecife convertido en isla", "Imagen: Planet Labs")))),

    outro("Dime en comentarios qué país quieres en el próximo."),
])

for V in (GL, AR, CN):
    for s in V["stories"]:
        s.setdefault("elements", {})
    json.dump(V, open(f"specs/{V['name']}.json", "w"), ensure_ascii=False, indent=1)
    print(V["name"])
