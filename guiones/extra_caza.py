# «Cuando Franco iba de caza, había que tener cuidado»
# Fuentes (26-12-2026, por el buscador): Reuters en The Press (27-12-1961), Curistoria (sobre un libro de Manuel Vicent), The Spectator (1962)
#  dic-1961: le revienta un cañón de la escopeta al tirar a una paloma; índice, pulgar y palma de la mano izquierda; un mes de escayola; en julio de 1962 nombra vicepresidente a Muñoz Grandes
#  1-2-1964, Mudela (Ciudad Real): los perdigones de Fraga le dan a Carmen Franco en las posaderas; no fue grave
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAR, MUD = [-3.77, 40.52], [-3.4, 38.6]
F, M, C = "franco_mayor", "fraga_traje", "carmen_franco"
GUION = {
    "name": "extra_caza",
    "cover_text": ["MUDELA, 1964", "SE LE FUE EL TIRO", "A LA HIJA DE FRANCO"],
    "cover_cast": [{"who": M, "x": 300, "gest": "duda"}, {"who": C, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 39.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MUD, "CIUDAD REAL", 0.3)],
             "media": [sc("caza", "Ciudad Real, 1964", who=[M], pum=True)],
             "lines": [L("Cuentan que un ministro de Franco le pegó un tiro a su hija. En el culo.", ["ministro", "Franco", "tiro", "hija.", "culo."])]},
    "stories": [
        story("fra", "España", [-3.7, 39, 3000], ["es"], [pin(MUD, "CIUDAD REAL")],
              [sc("atril", "Manuel Fraga", who=M, fondo="liso"), sc("caza", "Perdigones, no balas", at("fra2"), who=[C], arma=False, text="No fue grave")],
              [L("El ministro era Manuel Fraga. Estaban cazando perdices, y se le fue el disparo.", ["Manuel", "Fraga.", "perdices,", "disparo."], card=title("Fraga, de caza", "Fuente: Curistoria", "FEBRERO DE 1964")),
               L("Eran perdigones pequeños, y la cosa quedó en un susto.", ["perdigones", "pequeños,", "susto."])]),
        story("man", "España", [-3.7, 39.6, 3000], ["es"], [pin(PAR, "MADRID")],
              [sc("caza", "Diciembre de 1961", who=[F], pum=True), sc("caza", "La mano izquierda", at("man2"), who=[F], venda=True, text="Un mes de escayola")],
              [L("Franco tuvo menos suerte. Tres años antes, le reventó la escopeta en la mano.", ["Franco", "suerte.", "reventó", "escopeta", "mano."], card=title("Le explotó la escopeta", "Fuente: Reuters", "DICIEMBRE DE 1961")),
               L("Pasó por el hospital, y estuvo un mes con la mano escayolada.", ["hospital,", "mes", "mano", "escayolada."])]),
        story("vic", "España", [-3.7, 39.6, 3000], ["es"], [pin(PAR, "MADRID")],
              [sc("periodico", "Julio de 1962", titulo="YA HAY VICEPRESIDENTE", sello="1962", sello_t=1.6, tachar=False)],
              [L("Y unos meses después, por primera vez, nombró un vicepresidente. Por si acaso.", ["primera", "vicepresidente.", "acaso."], card=title("Un número dos", "Fuente: The Spectator", "JULIO DE 1962"))]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(PAR, "MADRID")],
              [sc("caza", "¿Conocías la historia?", who=[M, C], arma=False)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🔫 Cuentan que un ministro de Franco le pegó un tiro a su hija. En el culo.\n\n• Se cuenta que fue el 1 de febrero de 1964, en una cacería de perdices en Mudela (Ciudad Real): a Manuel Fraga se le fue el disparo y los perdigones alcanzaron a Carmen Franco. No fue grave\n• En diciembre de 1961, a Franco le había reventado la escopeta mientras tiraba a una paloma. Se hirió la mano izquierda y llevó escayola un mes\n• En julio de 1962 nombró por primera vez un vicepresidente, Agustín Muñoz Grandes\n\n¿La conocías? 👇\n\nFuentes: Reuters (1961), The Spectator (1962), Curistoria. Caricaturas y animaciones: G24.\n#franco #fraga #historiadeespaña #curiosidades #g24",
}
