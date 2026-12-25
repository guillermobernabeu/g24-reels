# «Tinta contra la pantalla por un guante»: el estreno de Gilda en Madrid
# Fuentes (25-12-2026, por el buscador): eCartelera (9 curiosidades de Gilda), Marie Claire, Universidad Complutense (Rita Hayworth en la España de Franco)
#  estreno en el Palacio de la Música, 22-12-1947; un grupo lanzó tinta a la pantalla; la Iglesia la calificó de «gravemente peligrosa»; los altercados no afectaron a la taquilla
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
R, O = "rita_hayworth", "censor"
GUION = {
    "name": "extra_gilda",
    "cover_text": ["MADRID, 1947", "TIRARON TINTA AL CINE", "POR UN GUANTE"],
    "cover_cast": [{"who": R, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("gilda", "Madrid, diciembre de 1947", tinta=1.8)],
             "lines": [L("En Madrid tiraron tinta contra la pantalla de un cine. Por culpa de un guante.", ["tinta", "pantalla", "cine.", "guante."])]},
    "stories": [
        story("pel", "Madrid", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("gilda", "Rita Hayworth es Gilda", text="Palacio de la Música"), sc("atril", "Rita Hayworth", at("pel2"), who=R, fondo="liso")],
              [L("La película era Gilda, y la protagonista, Rita Hayworth.", ["película", "Gilda,", "Rita", "Hayworth."], card=title("El estreno de Gilda", "Fuente: eCartelera", "DICIEMBRE 1947")),
               L("En la escena más famosa canta, baila y se quita un guante. Nada más.", ["famosa", "canta,", "guante.", "Nada"])]),
        story("igl", "España", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "La nota de la Iglesia", titulo="CALIFICACIÓN MORAL", sub="Película: Gilda", sellos=[{"text": "PELIGROSA", "t": 1.6}]), sc("gilda", "Tinta a la pantalla", at("igl2"), tinta=1.2)],
              [L("Pero en la España de Franco eso era un escándalo. La Iglesia la llamó gravemente peligrosa.", ["Franco", "escándalo.", "Iglesia", "peligrosa."], card=title("«Gravemente peligrosa»", "Fuente: Marie Claire", "ESPAÑA, 1947")),
               L("Y en el cine, un grupo lanzó tinta negra contra la pantalla.", ["grupo", "tinta", "negra", "pantalla."])]),
        story("fin", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("gilda", "Todos querían verla", text="Cines llenos")],
              [L("¿Y qué pasó? Que con tanto lío, todo el mundo quiso verla. Fue un éxito.", ["lío,", "mundo", "verla.", "éxito."], card=title("Un éxito de taquilla", "Fuente: eCartelera", "1948"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("gilda", "¿Y tú, la has visto?")],
              [L("¿Has visto Gilda? Te leo en comentarios.", ["visto", "Gilda?", "comentarios."], card=title("¿La has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 En Madrid tiraron tinta contra la pantalla de un cine. Por culpa de un guante.\n\n• Gilda, con Rita Hayworth, se estrenó en el Palacio de la Música en diciembre de 1947\n• La Iglesia la calificó de «gravemente peligrosa»\n• Un grupo lanzó tinta negra a la pantalla. Aun así, los altercados no frenaron la taquilla\n\n¿La has visto? 👇\n\nFuentes: eCartelera, Marie Claire, Universidad Complutense. Caricaturas y animaciones: G24.\n#gilda #ritahayworth #cine #franco #g24",
}
