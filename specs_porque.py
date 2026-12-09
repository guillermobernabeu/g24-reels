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

# Versión 2 (9-12-2026, tarde): hilo conductor en cada vídeo, palabras de calle, público joven.
# Cada vídeo: gancho → 3 «pistas» o «pasos» que se encadenan → frase de cierre que lo ata todo → avance del siguiente.

# ─────────────────────────── 1 · GROENLANDIA ───────────────────────────
GL = dict(name="porque_01_groenlandia", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[-42, 70, 900], drift=[40, 6, 2.6], lead=0.05, tail=0.0, title_until=2.2,
         title=[["¿POR QUÉ", 90, WHITE], ["TRUMP QUIERE", 84, WHITE], ["GROENLANDIA?", 118, RED]],
         lines=[L("intro", "Trump quiere quedarse con una isla de hielo donde vive menos gente que en Ávila.",
                  keys=["isla", "hielo", "Ávila."]),
                L("intro2", "Parece una locura… hasta que miras el mapa. Te doy tres pistas.",
                  keys=["locura…", "mapa.", "tres", "pistas."])]),

    dict(id="sitio", cam=[-45, 68, 1900], lines=[
        L("g1", "Pista uno: está justo en medio, entre Estados Unidos y Rusia.",
          "Pista 1: está justo en medio, entre EE. UU. y Rusia.", ["Pista", "1:", "medio,"]),
        L("g2", "Si Rusia lanzara un misil contra Estados Unidos, el camino más corto pasaría por encima de la isla.",
          "Si Rusia lanzara un misil contra EE. UU., el camino más corto pasaría por encima de la isla.", ["misil", "más", "corto"]),
        L("g3", "Por eso Estados Unidos ya tiene allí una base, Pituffik, que vigila el cielo día y noche.",
          "Por eso EE. UU. ya tiene allí una base, Pituffik, que vigila el cielo día y noche.", ["base,", "vigila", "cielo"])],
        elements=dict(pill="PISTA 1 · ESTÁ EN MEDIO",
                      countries=[dict(code="GL", at=0.8)],
                      flags=[dict(code="us", xy=[80, 640], at=at("g1", 1.0)), dict(code="gl", xy=[80, 760], at=0.8)],
                      frontlines=[dict(pts=[[55, 70], [20, 80], [-20, 83], [-68.7, 76.5], [-90, 62]],
                                       at=at("g2", 0.3), dur=1.8, color=[255, 255, 255])],
                      pins=[dict(lon=-68.7, lat=76.53, label="PITUFFIK", sub="base de EE. UU.", at=at("g3", 0.3))],
                      cards=cards(ph("gl", 2, at("g1", 0.3), "La bahía de la base de Pituffik", NASA),
                                  ph("gl", 1, at("g3", 0.2), "Un avión en la base de Pituffik", NASA)))),

    dict(id="bajo", cam=[-46, 63, 3400], lines=[
        L("m1", "Pista dos: lo que hay debajo del hielo. Metales que necesitan tu móvil, los coches eléctricos y los aviones de guerra.",
          "Pista 2: lo que hay debajo del hielo. Metales que necesitan tu móvil, los coches eléctricos y los aviones de guerra.",
          ["Pista", "2:", "móvil,", "eléctricos"]),
        L("m2", "Se llaman tierras raras. Y hoy casi todas pasan por China antes de llegar a las fábricas.",
          keys=["tierras", "raras.", "China"]),
        L("m3", "O sea: si China dice que no, muchas fábricas se quedan sin piezas. Groenlandia sería otra salida.",
          keys=["sin", "piezas.", "otra", "salida."])],
        elements=dict(pill="PISTA 2 · LO QUE HAY DEBAJO",
                      countries=[dict(code="GL", at=0.6)],
                      pins=[dict(lon=-45.9, lat=60.97, label="TIERRAS RARAS", sub="sur de Groenlandia", at=at("m1", 2.0))],
                      flags=[dict(code="cn", xy=[80, 640], at=at("m2", 1.4))],
                      cards=cards(ph("gl", 3, at("m1", 0.2), "El hielo de Groenlandia desde el aire", NASA),
                                  ph("gl", 5, at("m1", 3.2), "Montañas llenas de minerales"),
                                  ph("gl", 4, at("m2", 1.2), "La mayor mina de tierras raras está en China", "Imagen: NASA")))),

    dict(id="puerta", cam=[-25, 64, 1700], lines=[
        L("a1", "Pista tres: el hielo se está derritiendo, y se abren caminos nuevos por el mar, justo al lado de la isla.",
          "Pista 3: el hielo se está derritiendo, y se abren caminos nuevos por el mar, justo al lado de la isla.",
          ["Pista", "3:", "derritiendo,", "caminos"]),
        L("a2", "Por eso, en septiembre, Trump anunció un acuerdo para controlar la seguridad de Groenlandia para siempre.", nocap=True),
        L("a3", "Dinamarca, de la que forma parte la isla, dice que sigue siendo suya.", keys=["sigue", "siendo", "suya."]),
        L("a4", "Así que no es solo hielo: es un vigilante, una mina y una puerta. Todo en una isla.",
          keys=["vigilante,", "mina", "puerta."])],
        elements=dict(pill="PISTA 3 · UNA PUERTA",
                      countries=[dict(code="GL", at=0.6), dict(code="DK", at=at("a3", 0.0))],
                      flags=[dict(code="dk", xy=[80, 640], at=at("a3", 0.0))],
                      pins=[dict(lon=-51.7, lat=64.18, label="NUUK", sub="la capital", at=at("a1", 0.6))],
                      people=[dict(name="Donald Trump", role="Presidente de EE. UU.", xy=[560, 800], at=at("a2", 0.1)),
                              dict(name="Mette Frederiksen", role="Primera ministra de Dinamarca", at=at("a3", 0.1))],
                      cards=cards(ph("gl", 6, at("a1", 0.3), "Nuuk, la capital de Groenlandia"),
                                  news(at("a2", -0.2), "a2",
                                       "Trump anuncia acuerdo por Groenlandia: «otorga a Estados Unidos el control permanente sobre la seguridad»",
                                       "18 SEP 2026", EXPANSION, note="Titular · fuente: Expansión", keys=[])))),

    outro("En el próximo vídeo: el atajo que aparece cuando se derrite el hielo."),
])

# ─────────────────────────── 2 · EL ÁRTICO ───────────────────────────
ROUTE = [[121.5, 29.9], [135, 38], [150, 48], [170, 62], [-169, 66], [178, 71], [160, 73], [140, 76], [110, 78],
         [80, 76], [60, 74], [35, 70.5], [15, 70], [5, 62], [4.4, 51.9]]
SUEZ = [[121.5, 29.9], [114, 18], [104, 2], [95, 6], [80, 6], [60, 13], [43.4, 12.6], [38, 20], [32.5, 30],
        [25, 34], [10, 37.5], [-5.6, 36], [-10, 43], [-5, 48.5], [4.4, 51.9]]
AR = dict(name="porque_02_artico", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[40, 82, 1000], drift=[60, 2, 2.4], lead=0.05, tail=0.0, title_until=2.2,
         title=[["EL ATAJO", 110, WHITE], ["QUE ABRE", 84, WHITE], ["EL DESHIELO", 112, RED]],
         lines=[L("intro", "Hay un atajo en el mar que solo existe porque el hielo se está derritiendo. Y todos lo quieren.",
                  keys=["atajo", "derritiendo.", "todos"])]),

    dict(id="abajo", cam=[50, 32, 620], lines=[
        L("r1", "Casi todo lo que compras hecho en China llega en barco. Y el camino normal va por abajo, dando media vuelta al mundo.",
          keys=["barco.", "abajo,", "media", "vuelta"])],
        elements=dict(pill="EL CAMINO DE SIEMPRE",
                      countries=[dict(code="CN", at=0.5)],
                      frontlines=[dict(pts=SUEZ, at=at("r1", 2.0), dur=3.0, color=[255, 255, 255])],
                      pins=[dict(lon=121.5, lat=29.9, label="CHINA", at=at("r1", 0.8)),
                            dict(lon=4.4, lat=51.9, label="EUROPA", at=at("r1", 4.0))])),

    dict(id="atajo", cam=[95, 70, 1250], lines=[
        L("r2", "Pero en agosto, un barco chino hizo otro camino: por arriba, cruzando el Ártico.", nocap=True),
        L("r3", "Tardó unos veinte días: la mitad de lo normal. Y sin pasar cerca de zonas en guerra.",
          "Tardó unos 20 días: la mitad de lo normal. Y sin pasar cerca de zonas en guerra.", ["20", "días:", "mitad"])],
        elements=dict(pill="EL ATAJO POR ARRIBA",
                      frontlines=[dict(pts=ROUTE, at=at("r2", 0.6), dur=2.6, color=[255, 255, 255])],
                      flags=[dict(code="cn", xy=[80, 640], at=0.5)],
                      cards=cards(news(at("r2", -0.2), "r2", "¿Puede la nueva ruta del Ártico de China sustituir a los pasos de Oriente Medio?",
                                       "17 AGO 2026", ALJAZEERA, keys=[]),
                                  ph("ar", 5, at("r3", 0.0), "El «Dubai Tower», el barco chino del atajo")))),

    dict(id="rusia", cam=[90, 72, 2200], lines=[
        L("u1", "Pero hay un problema: el atajo pasa pegado a la costa de Rusia. Y Rusia cobra por usarlo.",
          keys=["problema:", "Rusia.", "cobra"]),
        L("u2", "Además, todavía hay hielo. Hacen falta rompehielos: barcos gigantes que abren el camino. Y el que más tiene es Rusia.",
          keys=["rompehielos:", "abren", "camino."]),
        L("u3", "Este año ha pasado por ahí más carga que nunca. Y Rusia quiere tenerlo abierto todo el año desde dos mil veintisiete.",
          "Este año ha pasado por ahí más carga que nunca. Y Rusia quiere tenerlo abierto todo el año desde 2027.",
          ["más", "que", "nunca.", "2027."])],
        elements=dict(pill="EL DUEÑO DEL ATAJO",
                      countries=[dict(code="RU", at=0.7)],
                      flags=[dict(code="ru", xy=[80, 640], at=0.7)],
                      frontlines=[dict(pts=ROUTE[5:12], at=0.5, dur=1.6, color=[255, 40, 40])],
                      cards=cards(ph("ar", 1, at("u1", 0.2), "El hielo del Ártico desde el espacio", NASA),
                                  ph("ar", 6, at("u2", 0.6), "Un rompehielos nuclear ruso"),
                                  dict(type="stat", at=at("u3", 0.0), title="El atajo ruso del Ártico",
                                       rows=[["Récord", "más carga que nunca en 2026"], ["2027", "abierto todo el año"]],
                                       note="Fuente: gCaptain (16 y 23 nov 2026)")))),

    dict(id="eeuu", cam=[-110, 68, 1600], lines=[
        L("e1", "¿Y Estados Unidos? Solo toca el Ártico por Alaska, y se ha quedado atrás.",
          "¿Y EE. UU.? Solo toca el Ártico por Alaska, y se ha quedado atrás.", ["Alaska,", "atrás."]),
        L("e2", "¿Te acuerdas de Groenlandia? Es la otra puerta del Ártico. Ahora entiendes por qué Trump la quiere.",
          keys=["Groenlandia?", "otra", "puerta"]),
        L("e3", "Cuanto más se derrite el hielo, más vale tener la llave del atajo.", keys=["llave", "atajo."])],
        elements=dict(pill="LA OTRA PUERTA",
                      countries=[dict(code="US", at=0.7), dict(code="GL", at=at("e2", 0.8))],
                      flags=[dict(code="us", xy=[80, 640], at=0.7), dict(code="gl", xy=[80, 760], at=at("e2", 0.8))],
                      pins=[dict(lon=-150, lat=64.8, label="ALASKA", at=at("e1", 1.4))],
                      cards=cards(ph("ar", 2, at("e1", 0.2), "Científicos de EE. UU. sobre el hielo del Ártico", NASA)))),

    outro("En el próximo vídeo: la isla que China ha fabricado de la nada."),
])

# ─────────────────────────── 3 · ISLAS DE CHINA ───────────────────────────
CN = dict(name="porque_03_islas_china", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[114, 16, 900], drift=[-6, -2, 2.8], lead=0.05, tail=0.0, title_until=2.2,
         title=[["CHINA", 120, WHITE], ["FABRICA", 100, WHITE], ["ISLAS", 190, RED]],
         lines=[L("intro", "China ha fabricado una isla de la nada, en pocos meses, en mitad del mar. Te explico cómo… y para qué.",
                  keys=["isla", "nada,", "cómo…", "qué."])]),

    dict(id="como", cam=[111.8, 16.6, 1800], lines=[
        L("c1", "Paso uno: buscan un arrecife, unas rocas de coral que están justo debajo del agua.",
          "Paso 1: buscan un arrecife, unas rocas de coral que están justo debajo del agua.", ["Paso", "1:", "coral"]),
        L("c2", "Paso dos: barcos aspiradora chupan arena del fondo y la escupen encima, hasta que sale del agua.",
          "Paso 2: barcos aspiradora chupan arena del fondo y la escupen encima, hasta que sale del agua.",
          ["Paso", "2:", "aspiradora", "arena"]),
        L("c3", "Paso tres: construyen. Esta se llama Antelope y mide casi seis kilómetros.", nocap=True),
        L("c4", "Y tiene una recta de más de tres kilómetros: justo lo que mide una pista de aviones.",
          "Y tiene una recta de más de 3 km: justo lo que mide una pista de aviones.", ["3", "km:", "pista", "aviones."])],
        elements=dict(pill="CÓMO SE HACE UNA ISLA",
                      countries=[dict(code="CN", at=0.6)],
                      pins=[dict(lon=111.6, lat=16.47, label="ANTELOPE", sub="isla nueva", at=at("c1", 0.8))],
                      cards=cards(ph("cn", 2, at("c1", 0.4), "Antelope: de arrecife a isla en pocos meses", "Imagen: Planet Labs · BBC", focus_y=0.3),
                                  ph("cn", 5, at("c2", 0.2), "Barcos aspiradora echando arena", "Imagen: Victor Robert Lee · Airbus"),
                                  news(at("c3", -0.2), "c3", "China completa la primera fase de obras en un arrecife disputado del mar de China Meridional, según imágenes",
                                       "19 AGO 2026", REUTERS, keys=[]),
                                  ph("cn", 3, at("c4", 0.1), "Obras en Antelope (febrero de 2026)", "Imagen: Vantor · Open Source Centre")))),

    dict(id="paraque", cam=[113.5, 12, 1400], lines=[
        L("p1", "¿Y para qué tanto esfuerzo? Este mar es como una autopista: por aquí pasa una parte enorme de lo que se compra en el mundo.",
          keys=["autopista:", "enorme"]),
        L("p2", "Además, tiene mucho pescado, y petróleo y gas escondidos bajo el fondo.", keys=["pescado,", "petróleo", "gas"]),
        L("p3", "Con islas, pistas y puertos en medio, China puede vigilar quién pasa. Como poner torres de vigilancia en la autopista.",
          keys=["vigilar", "torres"])],
        elements=dict(pill="PARA QUÉ LA QUIERE", tankers=True,
                      flags=[dict(code="cn", xy=[80, 640], at=0.6)],
                      pins=[dict(lon=112.89, lat=9.55, label="FIERY CROSS", sub="isla con pista", at=at("p3", 0.2)),
                            dict(lon=111.6, lat=16.47, label="ANTELOPE", at=at("p3", 0.6))],
                      cards=cards(ph("cn", 1, at("p2", 0.0), "Luces de barcos de pesca vistas desde el espacio", "Foto: NASA (ISS)"),
                                  ph("cn", 4, at("p3", 0.2), "Fiery Cross: otra isla china con pista y puerto", "Imagen: CSIS AMTI", focus_y=0.5)))),

    dict(id="pelea", cam=[114, 13, 1500], lines=[
        L("q1", "El problema: Vietnam y Filipinas dicen que ese mar también es suyo.", keys=["Vietnam", "Filipinas", "suyo."]),
        L("q2", "Y las normas del mar que firmaron casi todos los países dicen que una isla hecha a mano no te da el agua de alrededor.",
          keys=["hecha", "a", "mano"]),
        L("q3", "China responde que no es militar: que es para el tiempo, la pesca y la ciencia.", keys=["tiempo,", "pesca", "ciencia."]),
        L("q4", "Una isla falsa… pero con un poder muy real.", keys=["falsa…", "real."])],
        elements=dict(pill="EL PROBLEMA",
                      countries=[dict(code="VN", at=0.6), dict(code="PH", at=0.9)],
                      flags=[dict(code="vn", xy=[80, 640], at=0.6), dict(code="ph", xy=[80, 760], at=0.9)],
                      cards=cards(ph("cn", 6, at("q2", 0.0), "Antes y después: un arrecife convertido en isla", "Imagen: Planet Labs")))),

    outro("Y dime en comentarios qué país quieres en el próximo vídeo."),
])

for V in (GL, AR, CN):
    for s in V["stories"]:
        s.setdefault("elements", {})
    json.dump(V, open(f"specs/{V['name']}.json", "w"), ensure_ascii=False, indent=1)
    print(V["name"])
