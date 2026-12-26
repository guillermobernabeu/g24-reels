# «La capital fantasma»
# Fuentes (26-12-2026, por el buscador): NPR (2011), Atlas Obscura, Time, Wikipedia (gl)
#  traslado desde el 6-11-2005; convoy de 1.100 camiones el 11-11; razón oficial: Rangún congestionada; se cuenta lo del astrólogo; avenida de 20 carriles
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NAY, RAN = [96.1, 19.75], [96.15, 16.85]
G, C = "than_shwe", "conductora"
GUION = {
    "name": "extra_birmania",
    "cover_text": ["BIRMANIA, 2005", "LA CAPITAL FANTASMA", "CON 20 CARRILES VACÍOS"],
    "cover_cast": [{"who": G, "x": 540, "gest": "senala"}],
    "hook": {"cam": [97, 21, 1300], "drift": [0, 0, 1.12], "countries": ["mm"], "pins": [pin(NAY, "NAYPYIDAW", 0.3)],
             "media": [sc("avenida65", "Naypyidaw, Birmania")],
             "lines": [L("Esta avenida tiene veinte carriles. Y casi ningún coche.", ["20", "carriles.", "ningún", "coche."], "Esta avenida tiene 20 carriles. Y casi ningún coche.")]},
    "stories": [
        story("que", "Birmania", [97, 21, 1500], ["mm"], [pin(NAY, "NAYPYIDAW"), pin(RAN, "RANGÚN")],
              [sc("atril", "Than Shwe, el que mandaba", who=G, fondo="liso"), sc("avenida65", "La mudanza", at("que2"), noche=1, camiones=1, text="1.100 camiones")],
              [L("Es la capital de Birmania. La mandaron construir unos generales, en mitad del campo.", ["capital", "Birmania.", "generales,", "campo."], card=title("Una capital nueva", "Fuente: NPR", "NAYPYIDAW")),
               L("En dos mil cinco se mudaron de golpe, con más de mil camiones.", ["2005", "golpe,", "1.000", "camiones."], "En 2005 se mudaron de golpe, con más de 1.000 camiones.")]),
        story("por", "Birmania", [97, 21, 1500], ["mm"], [pin(NAY, "NAYPYIDAW"), pin(RAN, "RANGÚN")],
              [sc("lista", "¿Por qué?", who=G, titulo="LA RAZÓN", filas=[["Oficial: atascos", .8], ["Rumor: un astrólogo", 3.6]])],
              [L("Dijeron que la otra ciudad estaba llena. Pero la gente cuenta que se lo aconsejó un astrólogo.", ["llena.", "gente", "aconsejó", "astrólogo."], card=title("¿Un astrólogo?", "Fuente: NPR", "LO QUE SE CUENTA"))]),
        story("hoy", "Birmania", [97, 21, 1500], ["mm"], [pin(NAY, "NAYPYIDAW")],
              [sc("avenida65", "Casi vacía", text="Hoteles y avenidas sin gente")],
              [L("Hicieron hoteles, un parlamento y avenidas gigantes. Lo que faltaba era la gente.", ["hoteles,", "parlamento", "avenidas", "faltaba", "gente."], card=title("Falta la gente", "Fuente: Atlas Obscura", "CIUDAD CASI VACÍA"))]),
        story("q", "Birmania", [97, 21, 1300], ["mm"], [pin(NAY, "NAYPYIDAW")],
              [sc("avenida65", "¿Te mudarías?")],
              [L("¿Vivirías en una ciudad sin atascos, pero sin nadie? Te leo en comentarios.", ["ciudad", "atascos,", "nadie?", "comentarios."], card=title("¿Te mudarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛣️ Esta avenida tiene 20 carriles. Y casi ningún coche.\n\n• Naypyidaw es la capital de Birmania desde que los militares se mudaron allí en noviembre de 2005\n• Un solo convoy llevó 1.100 camiones con ministerios y soldados\n• El motivo oficial: Rangún estaba saturada y lejos del centro del país. Mucha gente cuenta otra cosa: que lo aconsejó un astrólogo. No está demostrado\n• Periodistas que la visitaron la describen como una ciudad casi vacía\n\n¿Vivirías allí? 👇\n\nFuentes: NPR, Atlas Obscura, Time. Caricaturas y animaciones: G24.\n#birmania #myanmar #ciudadfantasma #geografia #g24",
}
