# «La frontera que se movió por un faro»: Märket
# Fuentes (25-12-2026, por el buscador): Wikipedia, Amusing Planet, Atlas Obscura
#  3,3 hectáreas; frontera de 1809 por el centro; faro finlandés de 1885 en la parte sueca; frontera redibujada en los años 80 (1981 o 1985 según la fuente); se revisa cada 25 años
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

M, STO, HEL = [19.13, 60.3], [18.07, 59.33], [24.94, 60.17]
C = "conductora"
GUION = {
    "name": "extra_market",
    "cover_text": ["SUECIA Y FINLANDIA", "LA FRONTERA", "QUE MOVIÓ UN FARO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [19.5, 58.6, 2400], "drift": [0, 0, 1.12], "countries": ["se", "fi"], "pins": [pin(M, "MÄRKET", 0.3)],
             "media": [sc("market", "Croquis de la isla", mueve=2.0)],
             "lines": [L("Dos países movieron su frontera porque alguien construyó un faro en el lado equivocado.", ["frontera", "faro", "equivocado."])]},
    "stories": [
        story("isl", "Märket", [19.5, 58.8, 3300], ["se", "fi"], [pin(M, "MÄRKET"), pin(STO, "ESTOCOLMO", 0.5)],
              [sc("market", "Mitad y mitad", faro=99), sc("market", "El faro de 1885", at("isl2"))],
              [L("Märket es un islote en el mar Báltico. Media isla es de Suecia, y la otra media, de Finlandia.", ["Märket", "islote", "Suecia,", "Finlandia."], card=title("Media isla para cada uno", "Fuente: Amusing Planet", "MÄRKET")),
               L("En mil ochocientos ochenta y cinco, los finlandeses levantaron un faro en el sitio más alto.", ["1885,", "finlandeses", "faro", "alto."], "En 1885, los finlandeses levantaron un faro en el sitio más alto.", card=title("Un faro en lo más alto", "Fuente: Atlas Obscura", "1885"))]),
        story("err", "Märket", [19.5, 58.8, 3000], ["se", "fi"], [pin(M, "MÄRKET")],
              [sc("periodico", "El despiste", titulo="EL FARO, EN SUECIA", sello="¡UY!", sello_t=1.4, tachar=False), sc("market", "La solución", at("err2"), mueve=.8, text="Una frontera en forma de S")],
              [L("El problema: ese sitio era de Suecia.", ["problema:", "Suecia."], card=title("Estaba en Suecia", "Fuente: Atlas Obscura", "EL ERROR")),
               L("Y casi cien años después lo arreglaron. No movieron el faro: movieron la frontera.", ["100", "faro:", "frontera."], "Y casi 100 años después lo arreglaron. No movieron el faro: movieron la frontera.", card=title("Movieron la frontera", "Fuentes: Wikipedia · Amusing Planet", "AÑOS 80"))]),
        story("hoy", "Märket", [19.5, 58.8, 2700], ["se", "fi"], [pin(M, "MÄRKET")],
              [sc("market", "Así está hoy", mueve=-2, text="Mismo terreno para los dos")],
              [L("Ahora hace una curva rara para rodearlo, y nadie perdió terreno: cada país tiene lo mismo que antes.", ["curva", "nadie", "mismo"], card=title("Nadie perdió terreno", "Fuente: Wikipedia", "HOY"))]),
        story("q", "Märket", [19.5, 58.6, 2400], ["se", "fi"], [pin(M, "MÄRKET")],
              [sc("market", "Märket", mueve=.6)],
              [L("¿Tú habrías movido el faro o la frontera? Te leo en comentarios.", ["faro", "frontera?", "comentarios."], card=title("¿El faro o la frontera?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗼 Dos países movieron su frontera porque alguien construyó un faro en el lado equivocado.\n\n• Märket es un islote del Báltico: media isla sueca, media finlandesa\n• En 1885, los finlandeses levantaron un faro… en la parte de Suecia\n• Casi 100 años después lo arreglaron moviendo la frontera, que ahora hace una S\n• Nadie perdió terreno\n\n¿Tú habrías movido el faro o la frontera? 👇\n\nFuentes: Wikipedia, Amusing Planet, Atlas Obscura. Animaciones: G24.\n#market #suecia #finlandia #fronteras #g24",
}
