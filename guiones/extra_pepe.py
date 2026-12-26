# «Vente a Alemania, Pepe»
# Fuentes (26-12-2026, por el buscador): C. Sanz Díaz (Universidad de Murcia, 2008); Iberoamericana (A. Muñoz Sánchez, 2012); BOE 5-5-1960; Wikipedia (la película)
#  acuerdo del 29-3-1960; 770.529 salidas y 579.641 regresos entre 1960 y 1975 (75,2 %); película de 1971
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, MUN = [-3.7, 40.4], [11.58, 48.14]
P, F = "pescador", "franco_mayor"
GUION = {
    "name": "extra_pepe",
    "cover_text": ["ESPAÑA, 1960", "VENTE A ALEMANIA", "SE FUERON 770.000"],
    "cover_cast": [{"who": P, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [3, 46, 1500], "drift": [0, 0, 1.12], "countries": ["es", "de"], "pins": [pin(MAD, "ESPAÑA", 0.3), pin(MUN, "ALEMANIA", 0.6)],
             "media": [sc("maletas", "Rumbo a Alemania", destino="A ALEMANIA")],
             "lines": [L("Con Franco, setecientos setenta mil españoles hicieron la maleta para ir a Alemania.", ["770.000", "españoles", "maleta", "Alemania."], "Con Franco, 770.000 españoles hicieron la maleta para ir a Alemania.")]},
    "stories": [
        story("que", "España", [3, 46, 1600], ["es", "de"], [pin(MAD, "ESPAÑA"), pin(MUN, "ALEMANIA")],
              [sc("pergamino", "El acuerdo", titulo="ACUERDO DE 1960", sub="España y Alemania", flags=["es", "de"], sello="29-3-1960", sello_t=1.2), sc("duo", "El que manda y el que se va", at("que2"), a=F, b=P, na="Franco", nb="Pepe")],
              [L("En mil novecientos sesenta, los dos países firmaron un acuerdo. Alemania necesitaba obreros.", ["1960,", "acuerdo.", "Alemania", "obreros."], "En 1960, los dos países firmaron un acuerdo. Alemania necesitaba obreros.", card=title("Se buscan obreros", "Fuente: BOE, 1960", "EL ACUERDO")),
               L("Y a España le sobraban parados. Además, mandaban dinero a casa.", ["sobraban", "parados.", "dinero", "casa."])]),
        story("viv", "Alemania", [3, 46, 1600], ["es", "de"], [pin(MAD, "ESPAÑA"), pin(MUN, "ALEMANIA")],
              [sc("cine", "Hasta hicieron una película", titulo="VENTE A ALEMANIA, PEPE", sub="1971")],
              [L("Hasta hubo película: Vente a Alemania, Pepe. En ella, Pepe descubre que allí también se pasa mal.", ["película:", "Pepe.", "descubre", "mal."], card=title("Vente a Alemania, Pepe", "Fuente: Wikipedia", "CINE, 1971"))]),
        story("fin", "España", [3, 46, 1600], ["es", "de"], [pin(MAD, "ESPAÑA"), pin(MUN, "ALEMANIA")],
              [sc("lista", "¿Y se quedaron?", who=P, titulo="HASTA 1975", filas=[["Se fueron 770.000", .3], ["Volvieron 580.000", 1.6]])],
              [L("Pero la mayoría no se quedó. Tres de cada cuatro acabaron volviendo.", ["mayoría", "Tres", "cuatro", "volviendo."], card=title("Tres de cada cuatro", "Fuente: Universidad de Murcia", "LA VUELTA A CASA"))]),
        story("q", "España", [3, 46, 1500], ["es", "de"], [pin(MAD, "ESPAÑA"), pin(MUN, "ALEMANIA")],
              [sc("maletas", "¿Quién de tu familia?", destino="A ALEMANIA")],
              [L("¿Quién de tu familia se fue? Te leo en comentarios.", ["familia", "fue?", "comentarios."], card=title("¿Quién se fue?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧳 Con Franco, 770.000 españoles hicieron la maleta para ir a Alemania.\n\n• En marzo de 1960, España y la Alemania Federal firmaron un acuerdo para enviar trabajadores\n• Entre 1960 y 1975 se registraron 770.529 salidas y 579.641 regresos. Volvieron tres de cada cuatro\n• En 1971 se estrenó «Vente a Alemania, Pepe», la película más famosa sobre aquello\n\n¿Quién de tu familia se fue? 👇\n\nFuentes: Carlos Sanz Díaz (Universidad de Murcia), revista Iberoamericana, BOE. Caricaturas y animaciones: G24.\n#emigracion #alemania #años60 #historiadeespaña #g24",
}
