# «La cara de Franco duró 21 años más que Franco»
# Fuentes (26-12-2026, por el buscador): BOE 30-1-1995 (orden), Wikipedia (Spanish peseta), catálogos numismáticos, Diario de León
#  leyenda «FRANCISCO FRANCO CAUDILLO DE ESPAÑA POR LA G. DE DIOS»; peseta de 1947; sin valor desde el 1-1-1997
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, P = "franco_mayor", "pensionista"
GUION = {
    "name": "extra_peseta",
    "cover_text": ["LAS PESETAS", "CON LA CARA DE FRANCO", "¿HASTA CUÁNDO VALIERON?"],
    "cover_cast": [{"who": F, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("peseta65", "Una peseta", who=F)],
             "lines": [L("Franco murió en mil novecientos setenta y cinco. Pero siguió en tu bolsillo veintiún años más.", ["Franco", "1975.", "bolsillo", "21", "años"], "Franco murió en 1975. Pero siguió en tu bolsillo 21 años más.")]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("peseta65", "Lo que ponía alrededor", who=F, text="«Por la G. de Dios»")],
              [L("Su cara estaba en las monedas. Y alrededor ponía: Caudillo de España, por la gracia de Dios.", ["cara", "monedas.", "Caudillo", "gracia", "Dios."], card=title("Por la «G.» de Dios", "Fuente: Numista", "PESETA DE 1947"))]),
        story("abr", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("lista", "No cabía todo", who=F, titulo="«G.»", filas=[["De «gracia»", .6], ["Solo una letra", 2.0]]), sc("duo", "Y cambia la cara", at("abr2"), a=F, b="juan_carlos", na="Franco", nb="Juan Carlos")],
              [L("Lo de la gracia de Dios no cabía entero, así que ponían solo la primera letra.", ["gracia", "Dios", "primera", "letra."], card=title("Una letra sola", "Fuente: Numista", "LA ABREVIATURA")),
               L("Con el rey Juan Carlos salieron monedas nuevas. Pero las viejas seguían valiendo.", ["rey", "nuevas.", "viejas", "valiendo."])]),
        story("fin", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("peseta65", "1 de enero de 1997", who=F, retira=2.2, sello="SIN VALOR")],
              [L("Hasta el uno de enero de mil novecientos noventa y siete. Ese día dejaron de valer.", ["1", "enero", "1997.", "valer."], "Hasta el 1 de enero de 1997. Ese día dejaron de valer.", card=title("Adiós a esas pesetas", "Fuente: BOE, enero de 1995", "1997"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("peseta65", "¿Guardas alguna?", who=F)],
              [L("¿Queda alguna en algún cajón de tu casa? Te leo en comentarios.", ["alguna", "cajón", "comentarios."], card=title("¿Guardas alguna?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪙 Franco murió en 1975. Pero siguió en tu bolsillo 21 años más.\n\n• Las pesetas llevaban su cara y la frase «Francisco Franco Caudillo de España por la G. de Dios». La G. era de «gracia»\n• Con Juan Carlos I se acuñaron monedas nuevas, pero las viejas siguieron valiendo\n• Una orden de 1995 las dejó sin valor desde el 1 de enero de 1997\n\n¿Guardas alguna? 👇\n\nFuentes: BOE, Numista, Wikipedia. Caricaturas y animaciones: G24.\n#pesetas #monedas #franco #historiadeespaña #g24",
}
