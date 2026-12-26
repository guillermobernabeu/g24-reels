# «El chiste más famoso contra Franco no se publicó nunca»
# Fuentes (26-12-2026, por el buscador): Libertad Digital (1-8-2015), Público, Wikipedia
#  La Codorniz, 1941-1978, lema «la revista más audaz para el lector más inteligente»; el parte «reina un fresco general procedente de Galicia» nunca se publicó: lo negó su director, Álvaro de Laiglesia; una crítica le costó cuatro meses de cierre
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, GAL = [-3.7, 40.4], [-8.2, 43.0]
A, F, C = "alvaro_laiglesia", "franco_mayor", "censor"
GUION = {
    "name": "extra_codorniz",
    "cover_text": ["EL CHISTE DE FRANCO", "QUE TODOS LEYERON", "Y NADIE PUBLICÓ"],
    "cover_cast": [{"who": A, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GAL, "GALICIA", 0.3)],
             "media": [sc("parte", "El parte del tiempo")],
             "lines": [L("El chiste más famoso contra Franco no se publicó nunca. Y todos juraban haberlo leído.", ["chiste", "Franco", "nunca.", "todos", "leído."])]},
    "stories": [
        story("rev", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("libro", "Una revista de humor", titulo="LA CODORNIZ", sub="Humor, desde 1941"), sc("parte", "Lo que contaba la gente", at("rev2"), text="«Un fresco general»")],
              [L("En España había una revista de humor, La Codorniz.", ["revista", "humor,", "Codorniz."], card=title("La Codorniz", "Fuente: Wikipedia", "1941 – 1978")),
               L("Contaban que un día sacó este parte del tiempo: reina un fresco general, procedente de Galicia.", ["parte", "tiempo:", "fresco", "general,", "Galicia."])]),
        story("exp", "España", [-3.7, 40, 3000], ["es"], [pin(GAL, "GALICIA")],
              [sc("atril", "General y gallego", who=F, fondo="liso")],
              [L("El fresco era él. General, y gallego.", ["fresco", "General,", "gallego."], card=title("Un parte con trampa", "Fuente: Libertad Digital", "EL DOBLE SENTIDO"))]),
        story("neg", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Álvaro de Laiglesia", who=A, fondo="liso"), sc("periodico", "El desmentido", at("neg2"), titulo="EL FRESCO GENERAL", sello="NO SALIÓ", sello_t=.8, tachar=True)],
              [L("Pero su director lo negó siempre. Dijo que, de publicarlo, habría acabado en la cárcel.", ["director", "negó", "publicarlo,", "cárcel."], card=title("El director lo negó", "Fuente: Libertad Digital", "ÁLVARO DE LAIGLESIA")),
               L("El chiste se lo inventó la gente.", ["inventó", "gente."])]),
        story("cen", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Lo que sí pasó", who=C, titulo="LA CENSURA", filas=[["Multas", .5], ["Suspensiones", 1.4], ["4 meses cerrada", 2.4]])],
              [L("Lo que sí es verdad son los castigos. Una crítica le costó cuatro meses de cierre.", ["verdad", "castigos.", "cuatro", "meses", "cierre."], card=title("Cuatro meses cerrada", "Fuente: Público", "LA CENSURA"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "¿Te lo contaron?", a=A, b=F, na="El director", nb="El fresco")],
              [L("¿A ti también te lo contaron? Te leo en comentarios.", ["contaron?", "comentarios."], card=title("¿Te lo contaron?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌬️ El chiste más famoso contra Franco no se publicó nunca. Y todos juraban haberlo leído.\n\n• La Codorniz fue la gran revista de humor de la época (1941-1978)\n• Se contaba que publicó este parte del tiempo: «Reina un fresco general procedente de Galicia»\n• Su director, Álvaro de Laiglesia, lo negó: de haberlo publicado, habría acabado en la cárcel\n• Lo que sí tuvo fueron multas y suspensiones. Una crítica le costó cuatro meses de cierre\n\n¿A ti te lo contaron? 👇\n\nFuentes: Libertad Digital, Público, Wikipedia. Caricaturas y animaciones: G24.\n#franco #lacodorniz #humor #historiadeespaña #g24",
}
