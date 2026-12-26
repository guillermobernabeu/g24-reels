# «El pueblo español que Hollywood disfrazó de Valencia»
# Fuentes (26-12-2026, por el buscador): Valencia Plaza, El Debate, Wikipedia
#  El Cid (1961), rodaje de septiembre de 1960 a abril de 1961; Peñíscola hizo de Valencia; ~5.000 extras en un pueblo de ~2.500 vecinos; 380 personas transformaron las calles con escayola, pintura y madera; Bronston buscaba buena relación con el régimen
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PEN = [0.40, 40.36]
H, B = "charlton_heston", "samuel_bronston"
GUION = {
    "name": "extra_cid",
    "cover_text": ["PEÑÍSCOLA, 1961", "EL PUEBLO QUE HOLLYWOOD", "DISFRAZÓ DE VALENCIA"],
    "cover_cast": [{"who": H, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PEN, "PEÑÍSCOLA", 0.3)],
             "media": [sc("penis86", "Murallas de escayola", falsas=1.6)],
             "lines": [L("Esta no es Valencia. Es un pueblo que Hollywood disfrazó con murallas de escayola.", ["Valencia.", "pueblo", "Hollywood", "murallas", "escayola."])]},
    "stories": [
        story("que", "España", [-1, 40, 2900], ["es"], [pin(PEN, "PEÑÍSCOLA")],
              [sc("cine", "El Cid", titulo="EL CID", sub="Con Charlton Heston")],
              [L("Es Peñíscola. En mil novecientos sesenta y uno rodaron allí El Cid, con Charlton Heston.", ["Peñíscola.", "1961", "Cid,", "Charlton", "Heston."], "Es Peñíscola. En 1961 rodaron allí El Cid, con Charlton Heston.", card=title("Peñíscola hizo de Valencia", "Fuente: Valencia Plaza", "EL CID, 1961"))]),
        story("num", "España", [-1, 40, 2900], ["es"], [pin(PEN, "PEÑÍSCOLA")],
              [sc("lista", "El rodaje", who=H, titulo="PEÑÍSCOLA", filas=[["2.500 vecinos", .5], ["5.000 extras", 2.0]]), sc("penis86", "Un pueblo de mentira", at("num2"), falsas=.4, text="Escayola, pintura y madera")],
              [L("En el pueblo vivían dos mil quinientas personas. Y llegaron cinco mil extras.", ["2.500", "personas.", "5.000", "extras."], "En el pueblo vivían 2.500 personas. Y llegaron 5.000 extras.", card=title("El doble de extras", "Fuente: Valencia Plaza", "CINCO MESES")),
               L("Cambiaron las calles con escayola, pintura y madera.", ["calles", "escayola,", "pintura", "madera."])]),
        story("fra", "España", [-1, 40, 2900], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("duo", "Un buen negocio", a=B, b="franco_mayor", na="Bronston", nb="Franco")],
              [L("Al régimen le venía de perlas: un héroe español en todos los cines. Y el productor quería llevarse bien con Franco.", ["régimen", "héroe", "español", "cines.", "productor", "Franco."], card=title("A Franco le interesaba", "Fuente: Wikipedia", "PROPAGANDA GRATIS"))]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(PEN, "PEÑÍSCOLA")],
              [sc("penis86", "¿Has estado?")],
              [L("¿Has estado en Peñíscola? Te leo en comentarios.", ["Peñíscola?", "comentarios."], card=title("¿Has estado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏰 Esta no es Valencia. Es un pueblo que Hollywood disfrazó con murallas de escayola.\n\n• Es Peñíscola, que hizo de Valencia en «El Cid» (1961), con Charlton Heston\n• Pasaron unos 5.000 extras por un pueblo de unos 2.500 vecinos\n• Un equipo de 380 personas cambió las calles con escayola, pintura y madera\n• El productor, Samuel Bronston, buscaba buenas relaciones con el régimen de Franco\n\n¿Has estado en Peñíscola? 👇\n\nFuentes: Valencia Plaza, El Debate, Wikipedia. Caricaturas y animaciones: G24.\n#peñiscola #elcid #cine #historiadeespaña #g24",
}
