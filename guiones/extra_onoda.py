# «El soldado que no se enteró de que la guerra había acabado»: Hiroo Onoda
# Fuentes (25-12-2026, por el buscador): Wikipedia (Onoda y Norio Suzuki), The Week, The Philadelphia Inquirer
#  Lubang, 1945-1974; Suzuki lo encuentra el 20-2-1974; el mayor Taniguchi, ya librero, le da la orden el 9-3-1974. No se cuentan como gracia las muertes de vecinos: se mencionan sin dibujarlas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LUB, TOK = [120.12, 13.78], [139.69, 35.68]
ONO, SUZ = "hiroo_onoda", "norio_suzuki"
GUION = {
    "name": "extra_onoda",
    "cover_text": ["SIGUIÓ EN GUERRA", "29 AÑOS", "Y YA HABÍA ACABADO"],
    "cover_cast": [{"who": ONO, "x": 310, "gest": "duda"}, {"who": SUZ, "x": 770, "gest": "saluda"}],
    "hook": {"cam": [127, 22, 1800], "drift": [0, 0, 1.12], "countries": ["ph", "jp"], "pins": [pin(LUB, "LUBANG", 0.4)],
             "media": [sc("selva", "Hiroo Onoda", who=ONO, text="Filipinas")],
             "lines": [L("Este soldado siguió en guerra casi treinta años después de que la guerra acabara. Nadie le convencía.", ["soldado", "30", "años", "acabara.", "convencía."], "Este soldado siguió en guerra casi 30 años después de que la guerra acabara. Nadie le convencía.")]},
    "stories": [
        story("sel", "Lubang", [121, 14, 3900], ["ph"], [pin(LUB, "LUBANG")],
              [sc("selva", "Escondido en la selva", who=ONO), sc("selva", "Los papeles del cielo", at("sel2"), who=ONO, folletos=True)],
              [L("Hiroo Onoda era un teniente japonés. En mil novecientos cuarenta y cinco se quedó escondido en una isla de Filipinas.", ["Onoda", "japonés.", "1945", "isla", "Filipinas."], "Hiroo Onoda era un teniente japonés. En 1945 se quedó escondido en una isla de Filipinas.", title("Escondido en la selva", "Fuente: Wikipedia", "1945")),
               L("Le tiraron papeles desde el aire diciendo que la guerra había acabado. Pensó que era una trampa.", ["papeles", "acabado.", "trampa."])],
              [who(ONO, at("sel1", "Onoda"), "Hiroo Onoda", "Teniente japonés", "der", "explica", at("sel2"))]),
        story("suz", "Lubang", [128, 23, 1900], ["ph", "jp"], [pin(LUB, "LUBANG"), pin(TOK, "TOKIO", 0.5)],
              [sc("lista", "El plan de Suzuki", who=SUZ, titulo="BUSCO A…", filas=[["Un soldado: Onoda", 1.0], ["Un panda", 2.2], ["El yeti", 3.2]]), sc("selva", "El encuentro", at("suz1", "Y"), who=ONO, b=SUZ, text="Febrero de 1974")],
              [L("En mil novecientos setenta y cuatro, un joven japonés, Norio Suzuki, se fue a buscarlo. Y lo encontró.", ["1974,", "Suzuki,", "encontró."], "En 1974, un joven japonés, Norio Suzuki, se fue a buscarlo. Y lo encontró.", title("Un aventurero lo encuentra", "Fuente: Wikipedia", "20 FEB 1974")),
               L("Pero Onoda dijo que solo se rendía si se lo ordenaba su jefe.", ["Onoda", "rendía", "jefe."])],
              [who(SUZ, at("suz1", "Suzuki,"), "Norio Suzuki", "Explorador japonés", "der", "saluda", at("suz2"))]),
        story("fin", "Lubang", [122, 14.5, 3300], ["ph"], [pin(LUB, "LUBANG")],
              [sc("pergamino", "La última orden", titulo="ORDEN", sub="Cese de toda actividad", flags=["jp"], sellos=[{"text": "9 MAR 1974", "t": 1.8}]), sc("selva", "El final", at("fin2"), who=ONO, text="Marzo de 1974")],
              [L("Su antiguo jefe era ya librero. Tuvo que viajar hasta la isla para darle la orden.", ["jefe", "librero.", "isla", "orden."], card=title("El jefe era ya librero", "Fuentes: Wikipedia · The Week", "9 MAR 1974")),
               L("En esos años también había matado a vecinos de la isla. Filipinas le perdonó.", ["matado", "vecinos", "Filipinas", "perdonó."])]),
        story("q", "Lubang", [126, 20, 1900], ["ph", "jp"], [pin(LUB, "LUBANG")],
              [sc("selva", "Onoda y Suzuki", who=ONO, b=SUZ)],
              [L("¿Tú qué le habrías dicho? Te leo en comentarios.", ["dicho?", "comentarios."], card=title("¿Cómo le habrías convencido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌴 Este soldado siguió en guerra casi 30 años después de que la guerra acabara.\n\n• Hiroo Onoda se quedó escondido en la isla filipina de Lubang en 1945\n• Creyó que los avisos del final de la guerra eran una trampa\n• En 1974 lo encontró un joven explorador, Norio Suzuki\n• Solo se rindió cuando su antiguo jefe, que ya era librero, viajó a darle la orden\n• En esos años mató también a vecinos de la isla. Filipinas le perdonó\n\n¿Qué le habrías dicho? 👇\n\nFuentes: Wikipedia, The Week, The Philadelphia Inquirer. Caricaturas y animaciones: G24.\n#japon #filipinas #historia #segundaguerramundial #g24",
}
