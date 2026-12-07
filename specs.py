"""Guiones de los 5 vídeos (datos comprobados el 30-11-2026)."""
import json, os
W = 1080
WHITE, RED, GREY = (255, 255, 255), (235, 52, 52), (225, 225, 225)
SPAIN = [-3.7, 39.9, 3050]
FRONT = [[37.6, 49.7], [37.8, 49.0], [38.0, 48.6], [37.2, 48.3], [37.25, 47.8], [36.3, 47.6], [35.85, 47.45], [34.6, 47.2], [33.4, 46.75], [32.6, 46.6]]
TV, PAPER, AG = "tv", "paper", "agency"
EURONEWS = dict(kind=TV, outlet="Euronews", color=(0, 51, 153))
ALJ = dict(kind=TV, outlet="Al Jazeera", color=(170, 110, 0))


def L(id, text, caption=None, keys=(), say=None, nocap=False):
    d = dict(id=id, text=text, keys=list(keys))
    if caption: d["caption"] = caption
    if say: d["say"] = say
    if nocap: d["nocap"] = True
    return d


def intro(lines, text, cam=(-30, 38, 620)):
    return dict(id="intro", cam=list(cam), title=lines, lead=0.15, tail=0.1, lines=[L("intro", text, nocap=True)])


def outro(text="Sígueme para no perderte nada.", sub="Cada día, lo que mueve el mundo"):
    return dict(id="outro", cam=[10, 32, 900], title=[["SÍGUEME", 130, WHITE], [sub, 44, GREY]], lead=0.3, tail=1.0, lines=[L("outro", text, nocap=True)])


def news(at, reads, headline, date, src, note=None, keys=(), **kw):
    d = dict(type="news", at=at, reads=reads, headline=headline, date=date, keys=list(keys), **src)
    d["note"] = note or f"Titular traducido · fuente: {src['outlet']}"
    d.update(kw)
    return d


V = {}

# 1 ─ Las últimas 24 horas
V["01_ultimas_24_horas"] = dict(name="01_ultimas_24_horas", brand_sub="Las últimas 24 horas", stories=[
    intro([["LAS ÚLTIMAS", 64, WHITE], ["24 HORAS", 170, RED], ["EN GEOPOLÍTICA", 64, WHITE]], "Las últimas veinticuatro horas en geopolítica."),
    dict(id="es", cam=SPAIN, lines=[
        L("es1", "Última hora: España cambia de Gobierno.", keys=["Última", "hora:", "Gobierno."]),
        L("es2", "El Partido Popular gana con ciento treinta y dos escaños y suma mayoría absoluta con Vox.", "El PP gana con 132 escaños y suma mayoría absoluta con Vox.", ["PP", "132", "mayoría", "absoluta"]),
        L("es3", "Trump celebra la derrota electoral de Sánchez: merece perder.", nocap=True)],
        elements=dict(pill="ESPAÑA", countries=[dict(code="ES", flag="es", at=0.9)],
                      people=[dict(name="Alberto Núñez Feijóo", role="Gana el 29N", at={"line": "es2", "off": 0.3})],
                      cards=[dict(type="seats", at={"line": "es2", "off": 0.2}),
                             news({"line": "es3", "off": -0.2}, "es3", "Trump celebra la derrota electoral de Sánchez: «Merece perder»", "30 NOV 2026", EURONEWS, note="Titular · fuente: Euronews", keys=["Merece", "perder»"])])),
    dict(id="ua", cam=[32.5, 48.6, 2550], lines=[
        L("ua1", "En Ucrania, Zelenski responde a Trump.", keys=["Zelenski", "Trump."]),
        L("ua2", "Zelenski rechaza el acuerdo de Trump que hace pagar a Ucrania por la guerra.", nocap=True),
        L("ua3", "Pero ofrece un alto el fuego en la línea del frente.", keys=["alto", "fuego"])],
        elements=dict(pill="UCRANIA", countries=[dict(code="RU", tint=[140, 0, 0], outline=False, at=0.7), dict(code="BY", tint=[140, 0, 0], outline=False, at=0.7), dict(code="UA", flag="ua", at=1.0)],
                      pins=[dict(lon=30.52, lat=50.45, label="KIEV", at=1.2)],
                      frontlines=[dict(pts=FRONT, at={"line": "ua3", "off": 0.1}, dur=1.6)],
                      people=[dict(name="Volodímir Zelenski", role="Presidente de Ucrania", at={"line": "ua1", "off": 0.3})],
                      flags=[dict(code="us", xy=[80, 640], at={"line": "ua1", "off": 0.5})],
                      quotes=[dict(text="Alto el fuego en la línea de contacto", who="Zelenski a Al Jazeera, 29 nov", at={"line": "ua3", "off": 0.2})],
                      cards=[news({"line": "ua2", "off": -0.2}, "ua2", "Zelenski rechaza el acuerdo de Trump que «hace pagar a Ucrania por la guerra»", "29 NOV 2026", ALJ, keys=["rechaza"])])),
    dict(id="kp", cam=[121, 38.8, 2500], lines=[
        L("kp1", "Mientras, Kim Jong-un viaja a China.", keys=["Kim", "China."]),
        L("kp2", "Kim Jong-un inicia una visita de Estado a China invitado por Xi Jinping.", nocap=True),
        L("kp3", "Pekín y Pionyang quieren reforzar su alianza.", keys=["alianza."])],
        elements=dict(pill="COREA DEL NORTE · CHINA", countries=[dict(code="CN", flag="cn", at=1.0), dict(code="KP", flag="kp", at=1.2)],
                      pins=[dict(lon=116.4, lat=39.9, label="PEKÍN", at=1.4), dict(lon=125.75, lat=39.03, label="PIONYANG", at=1.4)],
                      frontlines=[dict(pts=[[125.75, 39.03], [121.5, 40.2], [116.4, 39.9]], at={"line": "kp1", "off": 0.4}, dur=1.4, color=[255, 255, 255])],
                      people=[dict(name="Kim Jong-un", role="Líder de Corea del Norte", at={"line": "kp1", "off": 0.3})],
                      cards=[news({"line": "kp2", "off": -0.2}, "kp2", "Kim Jong-un inicia una visita de Estado a China invitado por Xi Jinping", "30 NOV 2026", EURONEWS, note="Titular · fuente: Euronews", keys=["visita", "de", "Estado"])])),
    dict(id="or", cam=[56.4, 26.3, 3300], lines=[
        L("or1", "Y en Ormuz, la guerra del petróleo sigue.", keys=["Ormuz,", "petróleo"]),
        L("or2", "Diecisiete petroleros atacados solo en noviembre.", "17 petroleros atacados solo en noviembre.", ["17", "petroleros"]),
        L("or3", "El petróleo anota su primera subida semanal de noviembre por miedo al suministro.", nocap=True)],
        elements=dict(pill="ESTRECHO DE ORMUZ", tankers=True, countries=[dict(code="IR", tint=[140, 0, 0], at=0.8), dict(code="OM", at=1.0), dict(code="AE", at=1.0)],
                      pins=[dict(lon=56.3, lat=26.6, label="ORMUZ", sub="1 barco al día · antes 85", at=1.3)],
                      cards=[news({"line": "or3", "off": -0.2}, "or3", "El petróleo anota su primera subida semanal de noviembre por miedo al suministro", "27 NOV 2026", dict(kind=TV, outlet="CNBC", color=(0, 90, 160)), keys=["subida", "semanal"], image="media/hormuz_iss.jpg", credit="NASA · Ormuz desde el espacio")])),
    outro("Sígueme para no perderte las próximas veinticuatro horas.", "Cada día, las últimas 24 horas"),
])

# 2 ─ Ucrania: el precio de la paz
V["02_ucrania_precio_paz"] = dict(name="02_ucrania_precio_paz", brand_sub="Ucrania", stories=[
    intro([["¿CEDERÁ UCRANIA", 84, WHITE], ["EL DONBÁS?", 150, RED]], "¿Va a entregar Ucrania el Donbás para acabar la guerra?", cam=(20, 45, 700)),
    dict(id="moscu", cam=[37.6, 55.75, 2600], lines=[
        L("m1", "Doce de noviembre: los enviados de Trump aterrizan en Moscú.", "12 de noviembre: los enviados de Trump aterrizan en Moscú.", ["12", "Moscú."]),
        L("m2", "Zelenski descarta ceder el Donbás mientras los enviados de Trump llegan a Moscú.", nocap=True)],
        elements=dict(pill="MOSCÚ", countries=[dict(code="RU", flag="ru", at=0.9)],
                      pins=[dict(lon=37.62, lat=55.75, label="MOSCÚ", sub="Kushner y Witkoff con Putin", at=1.2)],
                      frontlines=[dict(pts=[[10, 51], [25, 54], [37.62, 55.75]], at=0.8, dur=1.4, color=[255, 255, 255])],
                      flags=[dict(code="us", xy=[80, 640], at=1.0)],
                      people=[dict(name="Vladímir Putin", role="Presidente de Rusia", at={"line": "m1", "off": 0.6})],
                      cards=[news({"line": "m2", "off": -0.2}, "m2", "Zelenski descarta ceder el Donbás mientras los enviados de Trump llegan a Moscú", "12 NOV 2026", dict(kind=PAPER, outlet="Kyiv Post", color=(20, 60, 130)), keys=["descarta", "ceder"])])),
    dict(id="donbas", cam=[37.6, 48.3, 3500], lines=[
        L("d1", "Washington presiona a Kiev para que ceda el Donbás.", keys=["presiona", "Donbás."]),
        L("d2", "La respuesta de Zelenski: así es imposible negociar.", keys=["imposible"])],
        elements=dict(pill="DONBÁS", countries=[dict(code="RU", tint=[140, 0, 0], outline=False, at=0.7), dict(code="UA", flag="ua", at=0.9)],
                      frontlines=[dict(pts=FRONT, at=1.0, dur=1.8)],
                      pins=[dict(lon=37.8, lat=48.0, label="DONETSK", sub="frente aproximado", at=1.5), dict(lon=39.3, lat=48.57, label="LUGANSK", at=1.7)],
                      people=[dict(name="Volodímir Zelenski", role="Presidente de Ucrania", at={"line": "d2", "off": 0.0})],
                      quotes=[dict(text="Así es imposible hablar con nosotros", who="Zelenski en Dublín, vía Kyiv Post", at={"line": "d2", "off": 0.3})])),
    dict(id="alto", cam=[32, 48.6, 2550], lines=[
        L("c1", "Zelenski rechaza el acuerdo de Trump que hace pagar a Ucrania por la guerra.", nocap=True),
        L("c2", "Su contraoferta: congelar la guerra donde está ahora.", keys=["congelar"])],
        elements=dict(pill="LA CONTRAOFERTA", countries=[dict(code="RU", tint=[140, 0, 0], outline=False, at=0.5), dict(code="UA", flag="ua", at=0.7)],
                      frontlines=[dict(pts=FRONT, at=0.6, dur=1.2, color=[255, 255, 255])],
                      quotes=[dict(text="Alto el fuego en la línea de contacto", who="Zelenski a Al Jazeera, 29 nov", at={"line": "c2", "off": 0.2})],
                      cards=[news(0.2, "c1", "Zelenski rechaza el acuerdo de Trump que «hace pagar a Ucrania por la guerra»", "29 NOV 2026", ALJ, keys=["rechaza"])])),
    dict(id="futuro", cam=[18, 49, 1300], lines=[
        L("q1", "Zelenski dice que Putin no se retirará. Y Trump insiste en que el acuerdo está cerca.", keys=["Putin", "Trump", "cerca."]),
        L("q2", "¿Paz congelada o guerra larga? Te leo en comentarios.", keys=["Paz", "guerra", "comentarios."])],
        elements=dict(countries=[dict(code="RU", tint=[140, 0, 0], outline=False, at=0.3), dict(code="UA", flag="ua", at=0.4)])),
    outro(),
])

# 3 ─ Rusia contra la OTAN
V["03_rusia_otan"] = dict(name="03_rusia_otan", brand_sub="Rusia y la OTAN", stories=[
    intro([["TRES MISILES RUSOS", 80, WHITE], ["EN POLONIA", 150, RED]], "Tres misiles de crucero rusos han caído en Polonia.", cam=(5, 45, 700)),
    dict(id="pl", cam=[22.6, 50.6, 3700], lines=[
        L("p1", "Veinte de noviembre: los restos aparecen en el sureste del país.", "20 de noviembre: los restos aparecen en el sureste del país.", ["20", "restos"]),
        L("p2", "Toman forma la OTAN 3.0 y el impacto de tres misiles Kh-101 en Polonia.", nocap=True, say="Toma forma la OTAN tres punto cero, y tres misiles rusos impactan en Polonia."),
        L("p3", "Polonia estudia una zona de exclusión aérea junto a su frontera.", keys=["exclusión", "aérea"])],
        elements=dict(pill="ÚLTIMA HORA · POLONIA", countries=[dict(code="BY", tint=[140, 0, 0], outline=False, at=0.6), dict(code="RU", tint=[140, 0, 0], outline=False, at=0.6), dict(code="PL", flag="pl", at=0.9)],
                      missiles=[dict(**{"from": [27.5, 51.0], "to": [22.24, 50.44]}, at=1.2), dict(**{"from": [27.5, 50.0], "to": [22.77, 50.02]}, at=1.6)],
                      pins=[dict(lon=22.24, lat=50.44, label="RUDNIK", sub="restos de Kh-101", at=2.6), dict(lon=22.77, lat=50.02, label="MOŁODYCZ", at=3.0)],
                      cards=[news({"line": "p2", "off": -0.2}, "p2", "Toman forma la OTAN 3.0 y el impacto de tres misiles Kh-101 en Polonia", "30 NOV 2026", dict(kind=PAPER, outlet="Defence24", color=(160, 20, 20)), keys=["Kh-101"])])),
    dict(id="lt", cam=[24.6, 55.0, 3400], lines=[
        L("l1", "En Lituania, los drones obligan a cerrar los aeropuertos de Vilna y Kaunas.", keys=["drones", "aeropuertos"])],
        elements=dict(pill="LITUANIA", countries=[dict(code="BY", tint=[140, 0, 0], outline=False, at=0.5), dict(code="LT", flag="lt", at=0.8)],
                      drones=[dict(**{"from": [27.8, 53.8], "to": [25.28, 54.69]}, at=1.0)],
                      pins=[dict(lon=25.28, lat=54.69, label="VILNA", sub="aeropuerto cerrado · 11 nov", at=1.2), dict(lon=23.9, lat=54.9, label="KAUNAS", at=1.4)])),
    dict(id="ro", cam=[26.5, 45.6, 3000], lines=[
        L("r1", "Y Rumanía contaba en agosto al menos veintitrés incursiones de drones este año.", "Y Rumanía contaba en agosto al menos 23 incursiones de drones este año.", ["23", "drones"]),
        L("r2", "Más que en los cuatro años anteriores juntos.", keys=["Más", "juntos."])],
        elements=dict(pill="RUMANÍA", countries=[dict(code="RO", flag="ro", at=0.8), dict(code="UA", outline=True, at=0.8)],
                      drones=[dict(**{"from": [31.5, 46.3], "to": [28.6, 45.2]}, at=0.9)],
                      cards=[dict(type="stat", at={"line": "r1", "off": 0.3}, title="Drones rusos en Rumanía", rows=[["23", "incursiones en 2026 (hasta agosto)"], ["18", "de 2022 a 2025"]], note="Fuente: Ministerio de Defensa rumano, vía ABC News")])),
    dict(id="otan", cam=[18, 52, 1500], lines=[
        L("o1", "La respuesta de Washington: la OTAN tres punto cero.", "La respuesta de Washington: la OTAN 3.0.", ["OTAN", "3.0."]),
        L("o2", "Quiere que Polonia, Alemania, Finlandia y Rumanía carguen con más defensa de Europa.", keys=["Polonia,", "Alemania,", "Finlandia", "Rumanía"]),
        L("o3", "¿Está Europa lista para defenderse? Te leo.", keys=["Europa", "defenderse?"])],
        elements=dict(pill="OTAN 3.0", countries=[dict(code="PL", flag="pl", at={"line": "o2", "off": 0.2}), dict(code="DE", flag="de", at={"line": "o2", "off": 0.5}), dict(code="FI", flag="fi", at={"line": "o2", "off": 0.8}), dict(code="RO", flag="ro", at={"line": "o2", "off": 1.1})],
                      flags=[dict(code="us", xy=[80, 640], at=0.6)])),
    outro(),
])

# 4 ─ Ormuz y la gasolina
V["04_ormuz_gasolina"] = dict(name="04_ormuz_gasolina", brand_sub="Petróleo e Irán", stories=[
    intro([["EL ESTRECHO QUE", 74, WHITE], ["TE SUBE", 150, RED], ["LA GASOLINA", 100, WHITE]], "El estrecho que te está subiendo la gasolina.", cam=(40, 30, 700)),
    dict(id="h", cam=[56.4, 26.3, 3300], lines=[
        L("h1", "Por aquí pasa más del veinte por ciento del petróleo del mundo.", "Por aquí pasa más del 20 % del petróleo del mundo.", ["20", "%", "petróleo"]),
        L("h2", "Y desde la guerra con Irán, está prácticamente cerrado.", keys=["cerrado."])],
        elements=dict(pill="ESTRECHO DE ORMUZ", tankers=True, countries=[dict(code="IR", tint=[140, 0, 0], at=0.8), dict(code="OM", at=1.0), dict(code="AE", at=1.0)],
                      pins=[dict(lon=56.3, lat=26.6, label="ORMUZ", at=1.2)], flags=[dict(code="ir", xy=[80, 640], at=1.0)])),
    dict(id="dato", cam=[56.9, 26.0, 3900], lines=[
        L("h3", "Antes cruzaban ochenta y cinco barcos al día. El veintidós de noviembre, uno.", "Antes cruzaban 85 barcos al día. El 22 de noviembre, uno.", ["85", "uno."]),
        L("h4", "Y diecisiete petroleros atacados solo este mes.", "Y 17 petroleros atacados solo este mes.", ["17", "atacados"])],
        elements=dict(tankers=True, countries=[dict(code="IR", tint=[140, 0, 0], at=0.0), dict(code="OM", at=0.0)],
                      cards=[dict(type="stat", at=0.3, title="Ormuz en cifras", rows=[["85", "barcos al día antes de la guerra"], ["1", "barco el 22 de noviembre"], ["17", "petroleros atacados en noviembre"]], note="Fuentes: IMF PortWatch y JMIC, vía Straits Daily Brief")])),
    dict(id="bloqueo", cam=[54, 27, 2300], lines=[
        L("b1", "El tráfico de petróleo por Ormuz cae un 40 %: ¿funcionan los ataques de Irán?", nocap=True, say="El tráfico de petróleo por Ormuz cae un cuarenta por ciento. ¿Funcionan los ataques de Irán?"),
        L("b2", "Irán promete usar todos los medios contra el bloqueo naval de Estados Unidos.", keys=["bloqueo", "naval"])],
        elements=dict(pill="BLOQUEO NAVAL", tankers=True, countries=[dict(code="IR", tint=[140, 0, 0], at=0.0), dict(code="SA", at=0.5), dict(code="IQ", at=0.5)],
                      flags=[dict(code="us", xy=[80, 640], at={"line": "b2", "off": 0.2})],
                      cards=[news(0.2, "b1", "El tráfico de petróleo por Ormuz cae un 40 %: ¿funcionan los ataques de Irán?", "24 NOV 2026", ALJ, keys=["40", "%:"], image="media/hormuz_iss.jpg", credit="NASA · Ormuz desde el espacio")])),
    dict(id="tu", cam=SPAIN, lines=[
        L("g1", "¿Y a ti? El Brent ha pasado de setenta y dos dólares a noventa y cinco.", "¿Y a ti? El Brent ha pasado de 72 $ a 95 $.", ["72", "95", "$."]),
        L("g2", "Y en España la inflación llegó al cuatro coma nueve por ciento en octubre.", "Y en España la inflación llegó al 4,9 % en octubre.", ["4,9", "%"])],
        elements=dict(pill="TU BOLSILLO", countries=[dict(code="ES", flag="es", at=0.9)],
                      cards=[dict(type="stat", at=0.4, title="Lo que pagas", rows=[["72 $", "Brent, 27 feb (antes de la guerra)"], ["95 $", "Brent, 27 nov"], ["4,9 %", "inflación en España, octubre"]], note="Fuentes: CNBC, Marketcalls e INE")])),
    outro(),
])

# 5 ─ España tras el 29N
V["05_espana_29n"] = dict(name="05_espana_29n", brand_sub="España", stories=[
    intro([["NUEVO GOBIERNO", 84, WHITE], ["¿QUÉ CAMBIA", 120, RED], ["PARA TI?", 120, WHITE]], "Nuevo Gobierno en España. ¿Qué cambia para ti?", cam=(-20, 35, 700)),
    dict(id="res", cam=SPAIN, lines=[
        L("e1", "El Partido Popular gana con ciento treinta y dos escaños y suma mayoría absoluta con Vox: ciento ochenta y cuatro.", "El PP gana con 132 escaños y suma mayoría absoluta con Vox: 184.", ["PP", "132", "184."]),
        L("e2", "Elecciones 29N: los comicios con más participación desde 1982.", nocap=True, say="Son las elecciones con más participación desde mil novecientos ochenta y dos.")],
        elements=dict(pill="ESPAÑA", countries=[dict(code="ES", flag="es", at=0.9)],
                      people=[dict(name="Alberto Núñez Feijóo", role="Gana el 29N", at={"line": "e1", "off": 0.3})],
                      cards=[dict(type="seats", at={"line": "e1", "off": 0.2}),
                             news({"line": "e2", "off": -0.2}, "e2", "Elecciones 29N: los comicios con más participación desde 1982", "30 NOV 2026", EURONEWS, note="Titular · fuente: Euronews", keys=["más", "participación"])])),
    dict(id="viv", cam=[-3.7, 40.3, 4200], lines=[
        L("v1", "Vivienda: un millón de casas en la legislatura y el fin de los topes al alquiler.", "Vivienda: un millón de casas y fin de los topes al alquiler.", ["millón", "topes"]),
        L("v2", "IVA del cuatro por ciento en la primera vivienda para menores de cuarenta años.", "IVA del 4 % en la primera vivienda para menores de 40 años.", ["4", "%", "40"])],
        elements=dict(pill="VIVIENDA", countries=[dict(code="ES", flag="es", at=0.0)],
                      pins=[dict(lon=-3.7, lat=40.42, label="MADRID", at=0.8)],
                      cards=[dict(type="stat", at=0.4, title="Las promesas en vivienda", rows=[["1 M", "viviendas en la legislatura"], ["4 %", "IVA 1.ª vivienda, menores de 40"], ["100 %", "avales públicos para comprar"]], note="Fuentes: programa del PP, vía Qué! e idealista")])),
    dict(id="imp", cam=[-3.0, 40.0, 3300], lines=[
        L("i1", "Impuestos: los jóvenes de dieciocho a treinta y cinco años no pagarían IRPF el primer año.", "Impuestos: jóvenes de 18 a 35 años sin IRPF el primer año.", ["IRPF"]),
        L("i2", "Y más deducción por hijo.", keys=["hijo."]),
        L("i3", "Ojo: son promesas, y dependen del pacto con Vox.", keys=["promesas,", "Vox."])],
        elements=dict(pill="IMPUESTOS", countries=[dict(code="ES", flag="es", at=0.0)],
                      cards=[dict(type="stat", at=0.3, title="Las promesas en impuestos", rows=[["0 %", "IRPF el primer año (18-35 años)"], ["+", "deducción por hijo en el IRPF"]], note="Fuentes: programa del PP, vía Política Electoral y OKDiario")])),
    dict(id="fuera", cam=[2, 46, 1700], lines=[
        L("r1", "Fuera, Macron felicita a Feijóo y Trump celebra la derrota de Sánchez.", keys=["Macron", "Trump"]),
        L("r2", "Las nuevas Cortes se constituyen el veintitrés de diciembre.", "Las nuevas Cortes se constituyen el 23 de diciembre.", ["23", "diciembre."])],
        elements=dict(pill="REACCIONES", countries=[dict(code="ES", flag="es", at=0.2)],
                      pins=[dict(lon=2.35, lat=48.86, label="PARÍS", sub="Macron felicita a Feijóo", at=0.8)],
                      flags=[dict(code="us", xy=[80, 640], at={"line": "r1", "off": 1.5})])),
    outro(),
])

os.makedirs("specs", exist_ok=True)
for k, v in V.items():
    for s in v["stories"]:
        s.setdefault("elements", {})
    json.dump(v, open(f"specs/{k}.json", "w"), ensure_ascii=False, indent=1)
print(list(V))
