"""Guion del reel «Las últimas 24 horas» del 8-12-2026 (datos comprobados ese día)."""
import json
WHITE, RED, GREY = (255, 255, 255), (235, 52, 52), (225, 225, 225)
TV, PAPER, AG = "tv", "paper", "agency"
AP = dict(kind=AG, outlet="AP", color=(200, 30, 30))
FOX = dict(kind=TV, outlet="FOX", color=(0, 51, 102))
EURONEWS = dict(kind=TV, outlet="Euronews", color=(0, 51, 153))
REUTERS = dict(kind=AG, outlet="Reuters", color=(255, 128, 0))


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


V = dict(name="2026-12-08_24h", tempo=1.18, brand_sub="Las últimas 24 horas", stories=[
    dict(id="intro", cam=[30, 40, 620], lead=0.15, tail=0.1,
         title=[["LAS ÚLTIMAS", 64, WHITE], ["24 HORAS", 170, RED], ["EN GEOPOLÍTICA", 64, WHITE]],
         lines=[L("intro", "Estados Unidos derriba su propio avión. Las últimas veinticuatro horas en geopolítica.", nocap=True)]),

    # 1 ─ Ormuz: fuego amigo y petrolero
    dict(id="or", cam=[56.4, 26.3, 3300], lines=[
        L("or1", "Empezamos en Ormuz, donde sigue la guerra con Irán.", keys=["Ormuz,", "guerra", "Irán."]),
        L("or2", "Estados Unidos admite que derribó otra nave suya por error en Oriente Medio.", nocap=True),
        L("or3", "El piloto se salvó. Y además ataca un petrolero que salía de Irán.", keys=["salvó.", "petrolero"])],
        elements=dict(pill="ESTRECHO DE ORMUZ", tankers=True,
                      countries=[dict(code="IR", tint=[140, 0, 0], at=0.8), dict(code="OM", at=1.0), dict(code="AE", at=1.0)],
                      pins=[dict(lon=56.3, lat=26.6, label="ORMUZ", at=1.2)],
                      flags=[dict(code="us", xy=[80, 640], at=1.0)],
                      cards=[news({"line": "or2", "off": -0.2}, "or2", "Estados Unidos admite que derribó otra nave suya por error en Oriente Medio",
                                  "6 DIC 2026", AP, note="Titular · fuente: AP", keys=["por", "error"],
                                  image="media/hormuz_iss.jpg", credit="NASA · Ormuz desde el espacio")])),

    # 2 ─ Israel: Eisenkot contra Netanyahu
    dict(id="il", cam=[35.0, 31.6, 3000], lines=[
        L("il1", "En Israel, Netanyahu puede perder el poder.", keys=["Netanyahu", "poder."]),
        L("il2", "Eisenkot dice que ha formado un nuevo Gobierno: un golpe para Netanyahu.", nocap=True)
        ],
        elements=dict(pill="ISRAEL", countries=[dict(code="IL", flag="il", at=0.9)],
                      pins=[dict(lon=35.21, lat=31.77, label="JERUSALÉN", at=1.2)],
                      people=[dict(name="Gadi Eisenkot", role="Quiere relevar a Netanyahu", at={"line": "il1", "off": 0.4})],
                      cards=[news({"line": "il2", "off": -0.2}, "il2", "Eisenkot dice que ha formado un nuevo Gobierno, un golpe para Netanyahu",
                                  "6 DIC 2026", FOX, keys=["nuevo", "Gobierno,"])])),

    # 3 ─ Europa: Kaliningrado
    dict(id="ka", cam=[21.5, 53.3, 5200], lines=[
        L("ka1", "En Europa, sube la tensión con Rusia por Kaliningrado.", keys=["tensión", "Kaliningrado."]),
        L("ka2", "Es un trozo de Rusia metido entre Polonia y Lituania.", keys=["Polonia", "Lituania."]),
        L("ka3", "Francia niega que Europa quiera bloquear Kaliningrado, y apoya a los países bálticos.", nocap=True)],
        elements=dict(pill="EUROPA · RUSIA",
                      countries=[dict(code="PL", flag="pl", at=0.9), dict(code="LT", flag="lt", at=1.1)],
                      pins=[dict(lon=20.5, lat=54.71, label="KALININGRADO", sub="Rusia", at={"line": "ka2", "off": 0.2})],
                      quotes=[dict(text="No tenemos ninguna pretensión territorial", who="Jean-Noël Barrot, ministro francés, 6 dic",
                                   at={"line": "ka3", "off": 1.2})],
                      cards=[news({"line": "ka3", "off": -0.2}, "ka3", "Francia niega que Europa quiera bloquear Kaliningrado y reafirma su apoyo a los países bálticos",
                                  "6 DIC 2026", EURONEWS, note="Titular · fuente: Euronews", keys=["bloquear", "Kaliningrado"])])),

    # 4 ─ Moscú: avión misterioso de EE. UU.
    dict(id="mo", cam=[33.0, 56.0, 2500], lines=[
        L("mo1", "Y en Moscú, un aterrizaje misterioso.", keys=["Moscú,", "misterioso."]),
        L("mo2", "Un avión del Gobierno de Estados Unidos aterriza en Moscú sin ninguna visita anunciada.", nocap=True),
        L("mo3", "Nadie ha dicho quién iba dentro.", keys=["quién", "dentro."])],
        elements=dict(pill="RUSIA",
                      countries=[dict(code="RU", tint=[140, 0, 0], outline=False, at=0.7), dict(code="LV", flag="lv", at=0.9)],
                      pins=[dict(lon=24.1, lat=56.95, label="RIGA", at=0.9), dict(lon=37.62, lat=55.75, label="MOSCÚ", at=1.1)],
                      frontlines=[dict(pts=[[24.1, 56.95], [28.5, 56.6], [33.0, 56.2], [37.62, 55.75]], at={"line": "mo1", "off": 0.4},
                                       dur=1.6, color=[255, 255, 255])],
                      flags=[dict(code="us", xy=[80, 640], at={"line": "mo1", "off": 0.6})],
                      cards=[news({"line": "mo2", "off": -0.2}, "mo2", "Un avión del Gobierno de EE. UU. aterriza en Moscú sin visita anunciada, según datos de vuelo",
                                  "6 DIC 2026", REUTERS, keys=["sin", "visita", "anunciada,"])])),

    dict(id="outro", cam=[10, 32, 900], lead=0.3, tail=1.0,
         title=[["SÍGUEME", 130, WHITE], ["@geo24news", 64, RED], ["Cada día, las últimas 24 horas", 44, GREY]],
         lines=[L("outro", "Sígueme en G24 News para no perderte las próximas veinticuatro horas.", nocap=True)]),
])

for s in V["stories"]:
    s.setdefault("elements", {})
json.dump(V, open(f"specs/{V['name']}.json", "w"), ensure_ascii=False, indent=1)
print(V["name"])
