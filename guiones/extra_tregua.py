# «La noche en que pararon la guerra para cantar villancicos»: tregua de Navidad de 1914
# Fuentes (25-12-2026, por el buscador): Deutsche Welle, El Orden Mundial, Billiken, BBC (T13)
#  frente occidental, cerca de Iprés; unos 100.000 soldados (estimación); villancicos, regalos, fútbol más bien improvisado; sin órdenes oficiales; pronto se reanudaron los ataques
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

YPR = [2.89, 50.85]
UK, DE = "soldado_uk14", "soldado_de14"
GUION = {
    "name": "extra_tregua",
    "cover_text": ["NAVIDAD DE 1914", "PARARON LA GUERRA", "PARA CANTAR"],
    "cover_cast": [{"who": UK, "x": 310, "gest": "saluda"}, {"who": DE, "x": 770, "gest": "brazos"}],
    "hook": {"cam": [4, 50.5, 2900], "drift": [0, 0, 1.12], "countries": ["gb", "de"], "pins": [pin(YPR, "IPRÉS", 0.4)],
             "media": [sc("tregua", "Navidad de 1914", fase="canto")],
             "lines": [L("Una Navidad, los soldados pararon la guerra ellos solos. Para cantar villancicos con el enemigo.", ["Navidad,", "pararon", "guerra", "villancicos", "enemigo."])]},
    "stories": [
        story("can", "Iprés, Bélgica", [4.5, 50.5, 3600], ["be", "gb", "de"], [pin(YPR, "IPRÉS")],
              [sc("tregua", "Las trincheras alemanas", fase="canto", a="", text="Nochebuena de 1914"), sc("tregua", "Los dos bandos cantan", at("can2"), fase="canto", text="Noche de paz")],
              [L("Era mil novecientos catorce, en la Primera Guerra Mundial. En Nochebuena, los alemanes pusieron arbolitos en sus trincheras y empezaron a cantar.", ["1914,", "Nochebuena,", "alemanes", "arbolitos", "cantar."], "Era 1914, en la Primera Guerra Mundial. En Nochebuena, los alemanes pusieron arbolitos en sus trincheras y empezaron a cantar.",
                 title("Noche de paz en las trincheras", "Fuentes: Deutsche Welle · BBC", "24 DIC 1914")),
               L("Y desde el otro lado, los británicos les contestaron cantando.", ["británicos", "contestaron", "cantando."])],
              [who(DE, at("can1", "alemanes"), "Los alemanes", "Frente occidental", "der", "brazos", at("can2")), who(UK, at("can2", "británicos"), "Los británicos", "Frente occidental", "der", "saluda")]),
        story("reg", "Iprés, Bélgica", [3.5, 50.6, 4300], ["be", "gb", "de"], [pin(YPR, "IPRÉS")],
              [sc("tregua", "Los regalos", fase="regalos", text="Tierra de nadie"), sc("tregua", "El balón", at("reg2"), fase="balon")],
              [L("Salieron sin armas y se dieron la mano. Se regalaron comida, tabaco y botones.", ["armas", "mano.", "comida,", "tabaco"], card=title("Regalos entre enemigos", "Fuentes: Deutsche Welle · El Orden Mundial", "25 DIC 1914")),
               L("Algunos hasta jugaron al fútbol. Dicen que participaron unos cien mil soldados.", ["fútbol.", "100.000", "soldados."], "Algunos hasta jugaron al fútbol. Dicen que participaron unos 100.000 soldados.")]),
        story("fin", "Frente occidental", [5, 49.5, 2800], ["be", "gb", "de", "fr"], [pin(YPR, "IPRÉS")],
              [sc("tregua", "Se acaba la tregua", fase="regalos", a=UK, b=DE)],
              [L("Nadie se lo había ordenado. A los pocos días volvieron los disparos, y la guerra duró casi cuatro años más.", ["Nadie", "disparos,", "4", "años"], "Nadie se lo había ordenado. A los pocos días volvieron los disparos, y la guerra duró casi 4 años más.", title("La guerra siguió casi 4 años", "Fuentes: El Orden Mundial · Billiken", "1914-1918"))]),
        story("q", "Iprés, Bélgica", [4, 50.5, 2700], ["gb", "de"], [pin(YPR, "IPRÉS")],
              [sc("tregua", "Navidad de 1914", fase="canto")],
              [L("¿A quién le darías tú una tregua hoy? Te leo en comentarios.", ["tregua", "hoy?", "comentarios."], card=title("¿A quién le darías una tregua?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎄 Una Navidad, los soldados pararon la guerra ellos solos.\n\n• Nochebuena de 1914, Primera Guerra Mundial, cerca de Iprés, en Bélgica\n• Los alemanes empezaron a cantar villancicos y los británicos les contestaron\n• Salieron de las trincheras sin armas y se intercambiaron regalos\n• Se calcula que participaron unos 100.000 soldados. Nadie se lo había ordenado\n\n¿A quién le darías una tregua hoy? 👇\n\nFuentes: Deutsche Welle, El Orden Mundial, BBC. Animaciones: G24.\n#navidad #historia #primeraguerramundial #paz #g24",
}
