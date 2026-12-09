"""Nicho G24: «Vivimos con la hora de Franco» (9-12-2026). Datos: BOE/Wikipedia (16-17 mar 1940), Euronews 27-3-2026, Maldita, elDiario.es 20-10-2025.
Fotos en media/hora/NN.* (las aporta Guillermo; no se suben al repo)."""
import json, glob

WHITE, RED, GREY = (255, 255, 255), (235, 52, 52), (225, 225, 225)
EURONEWS = dict(kind="tv", outlet="Euronews", color=(0, 61, 165))
ELDIARIO = dict(kind="paper", outlet="elDiario.es", color=(0, 90, 160))
SUB = "Lo que no ves"


def ph(n, at, label=None, credit="Foto: cedida", **kw):
    f = sorted(glob.glob(f"media/hora/{n:02d}.*"))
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


def at(line, off=0.0):
    return {"line": line, "off": off}


def news(a, reads, headline, date, src, note, **kw):
    return dict(type="news", at=a, reads=reads, headline=headline, date=date, keys=[], note=note, **src, **kw)


MERIDIANO = [[0, la] for la in range(84, -50, -2)]

V = dict(name="nicho_hora_franco", tempo=1.15, brand_sub=SUB, stories=[
    dict(id="intro", cam=[-3.7, 40.4, 900], drift=[30, 3, 2.6], lead=0.05, tail=0.0, title_until=2.2,
         title=[["VIVES CON", 92, WHITE], ["LA HORA", 92, WHITE], ["DE FRANCO", 128, RED]],
         lines=[L("intro", "Tu reloj sigue marcando la hora que puso Franco. Sí, en dos mil veintiséis. Y casi nadie lo sabe.",
                  "Tu reloj sigue marcando la hora que puso Franco. Sí, en 2026. Y casi nadie lo sabe.",
                  ["Franco.", "2026."])],
         elements=dict(countries=[dict(code="ES", at=0.4)],
                       cards=cards(ph(1, at("intro", 2.3), "Francisco Franco", "Foto: archivo")))),

    dict(id="1940", cam=[8, 47, 2200], lines=[
        L("f1", "En mil novecientos cuarenta, en plena Segunda Guerra Mundial, Franco adelantó todos los relojes de España una hora.",
          "En 1940, en plena Segunda Guerra Mundial, Franco adelantó todos los relojes de España una hora.",
          ["1940,", "una", "hora."]),
        L("f2", "Pasamos a tener la hora de Berlín, París y Roma.", keys=["Berlín,", "París", "Roma."])],
        elements=dict(pill="1940 · EL CAMBIO",
                      countries=[dict(code="ES", at=0.4), dict(code="DE", at=at("f2", 0.5)), dict(code="FR", at=at("f2", 0.9)),
                                 dict(code="IT", at=at("f2", 1.3))],
                      pins=[dict(lon=13.4, lat=52.52, label="BERLÍN", at=at("f2", 0.5)),
                            dict(lon=2.35, lat=48.86, label="PARÍS", at=at("f2", 0.9)),
                            dict(lon=12.5, lat=41.9, label="ROMA", at=at("f2", 1.3))],
                      cards=cards(ph(3, at("f1", 0.3), "El reloj de la Puerta del Sol, en Madrid")))),

    dict(id="mapa", cam=[-28, 32, 760], drift=[8, 4, 1.25], lines=[
        L("m1", "El problema: mira el mapa. La línea de Greenwich, la que marca la hora cero, pasa por España.",
          keys=["Greenwich,", "hora", "cero,"]),
        L("m2", "Portugal y Reino Unido, a nuestra altura, van una hora menos. Nosotros no.",
          keys=["Portugal", "Reino", "Unido,", "no."])],
        elements=dict(pill="LA HORA CERO PASA POR ESPAÑA",
                      frontlines=[dict(pts=MERIDIANO, at=at("m1", 1.0), dur=2.4, color=[255, 40, 40], width=12)],
                      countries=[dict(code="ES", at=0.4), dict(code="PT", at=at("m2", 0.2)), dict(code="GB", at=at("m2", 0.8))],
                      flags=[dict(code="pt", xy=[80, 640], at=at("m2", 0.2)), dict(code="gb", xy=[80, 760], at=at("m2", 0.8))],
                      pins=[dict(lon=0, lat=51.48, label="GREENWICH", sub="hora cero", at=at("m1", 2.2)),
                            dict(lon=-0.04, lat=39.99, label="CASTELLÓN", sub="la línea pasa por aquí", at=at("m1", 3.2))])),

    dict(id="hitler", cam=[4, 48, 1100], lines=[
        L("h1", "Mucha gente dice que lo hizo para hacerle un guiño a Hitler.", keys=["guiño", "Hitler."]),
        L("h2", "Los astrónomos lo matizan: era para ir con la Europa de entonces.", nocap=True),
        L("h3", "Pero cuando acabó la guerra, Reino Unido volvió a su hora… y España se quedó con la de Franco.",
          keys=["Reino", "Unido", "Franco."])],
        elements=dict(pill="¿FUE POR HITLER?",
                      countries=[dict(code="GB", at=at("h3", 0.4)), dict(code="ES", at=at("h3", 2.6))],
                      cards=cards(news(at("h2", -0.2), "h2",
                                       "El bulo del huso horario nazi en España: nos roba sueño, pero nos alinea con Europa",
                                       "27 MAR 2026", EURONEWS, "Titular · fuente: Euronews")))),

    dict(id="ti", cam=[-8.5, 42.8, 3000], lines=[
        L("t1", "¿Y a ti qué? En verano, en Galicia, el sol se pone sobre las diez de la noche.",
          "¿Y a ti qué? En verano, en Galicia, el sol se pone sobre las 10 de la noche.", ["Galicia,", "10", "noche."]),
        L("t2", "Por eso muchos expertos creen que comemos y cenamos tan tarde: nuestro reloj va por delante del sol.",
          keys=["cenamos", "tarde:", "sol."])],
        elements=dict(pill="¿Y A TI QUÉ?",
                      pins=[dict(lon=-9.26, lat=42.88, label="FISTERRA", sub="puesta de sol a las 22:00", at=at("t1", 1.0))],
                      cards=cards(ph(4, at("t1", 0.2), "Puesta de sol en Galicia"),
                                  ph(5, at("t2", 0.0), "Cenar tarde: muy de aquí")))),

    dict(id="europa", cam=[4.35, 50.85, 1700], lines=[
        L("e1", "En dos mil veinticinco, España pidió a Europa dejar de cambiar la hora.", nocap=True),
        L("e2", "Pero de momento no hay acuerdo, y la hora de Franco sigue ahí.", keys=["no", "hay", "acuerdo,", "Franco"])],
        elements=dict(pill="¿VA A CAMBIAR?",
                      flags=[dict(code="eu", xy=[80, 640], at=0.4)],
                      people=[dict(name="Pedro Sánchez", role="Presidente del Gobierno", xy=[560, 800], at=at("e1", 0.1))],
                      cards=cards(news(at("e1", -0.2), "e1", "El Gobierno propone a la Unión Europea acabar con el cambio de hora a partir de 2026",
                                       "20 OCT 2025", ELDIARIO, "Titular · fuente: elDiario.es"),
                                  ph(6, at("e2", 0.1), "El Parlamento Europeo")))),

    dict(id="outro", cam=[-3.7, 40.4, 900], lead=0.3, tail=1.2,
         title=[["¿PORTUGAL", 96, WHITE], ["O FRANCO?", 110, RED], ["Te leo en comentarios", 46, GREY], ["@geo24news", 56, RED]],
         lines=[L("outro", "¿Tú volverías a la hora de Portugal o te quedas con la de Franco? Te leo en comentarios. Sígueme en G24 News.",
                  say="¿Tú volverías a la hora de Portugal o te quedas con la de Franco? Te leo en comentarios. Sígueme en Ge veinticuatro News.",
                  nocap=True)]),
])

for s in V["stories"]:
    s.setdefault("elements", {})
json.dump(V, open(f"specs/{V['name']}.json", "w"), ensure_ascii=False, indent=1)
print(V["name"])
