# «El último país del mundo con televisión»: Bután, 1999
# Fuentes (26-12-2026, por el buscador): PBS Frontline, IPS (julio de 1998), IDFA, Foreign Service Journal, Wikipedia (BBS 1)
#  Antenas prohibidas; Mundial de 1998 en pantallas gigantes por permiso especial; tele e internet en junio de 1999, 25 años de reinado; el rey avisó de los pros y los contras
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TH = [89.64, 27.47]
R = "rey_butan"
GUION = {
    "name": "extra_butan",
    "cover_text": ["BUTÁN", "SIN TELEVISIÓN", "HASTA 1999"],
    "cover_cast": [{"who": R, "x": 540, "gest": "explica"}],
    "hook": {"cam": [89, 25, 1500], "drift": [0, 0, 1.12], "countries": ["bt"], "pins": [pin(TH, "BUTÁN", 0.3)],
             "media": [sc("butan100", "Reino de Bután", antena=True)],
             "lines": [L("En este país la televisión estuvo prohibida hasta mil novecientos noventa y nueve.", ["televisión", "prohibida", "1999."], "En este país la televisión estuvo prohibida hasta 1999.")]},
    "stories": [
        story("que", "Bután", [90, 26, 1900], ["bt"], [pin(TH, "TIMBU")],
              [sc("butan100", "En mitad del Himalaya", antena=True, text="Ni antenas")],
              [L("Es Bután, un reino escondido en el Himalaya. No querían perder su forma de vida.", ["Bután,", "reino", "Himalaya.", "vida."], card=title("El último país sin tele", "Fuente: PBS Frontline", "BUTÁN"))]),
        story("mun", "Bután", [90, 26, 1900], ["bt"], [pin(TH, "TIMBU")],
              [sc("butan100", "El Mundial de Francia", pantalla=True, text="Verano de 1998")],
              [L("¿Y qué lo cambió? El fútbol. En el Mundial del noventa y ocho pusieron pantallas gigantes, con un permiso especial.", ["fútbol.", "Mundial", "98", "pantallas", "gigantes,"], "¿Y qué lo cambió? El fútbol. En el Mundial del 98 pusieron pantallas gigantes, con un permiso especial.", card=title("Un permiso para el Mundial", "Fuente: IPS", "JULIO DE 1998"))]),
        story("rey", "Bután", [90, 26, 1900], ["bt"], [pin(TH, "TIMBU")],
              [sc("atril", "El rey de Bután", who=R, fondo="bt"), sc("lista", "Todo de golpe", at("rey2"), who=R, titulo="JUNIO 1999", filas=[["Televisión", .4], ["Internet", 1.2]])],
              [L("Al año siguiente el rey la autorizó. Pero avisó: tiene cosas buenas y cosas malas.", ["rey", "autorizó.", "buenas", "malas."], card=title("El aviso del rey", "Fuente: IDFA", "JUNIO DE 1999")),
               L("Y con la tele llegó también internet.", ["tele", "internet."])]),
        story("q", "Bután", [89, 25, 1500], ["bt"], [pin(TH, "BUTÁN")],
              [sc("butan100", "¿Podrías?", antena=True)],
              [L("¿Vivirías sin pantallas? Te leo en comentarios.", ["pantallas?", "comentarios."], card=title("¿Vivirías sin pantallas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📺 En este país la televisión estuvo prohibida hasta 1999.\n\n• Bután, en el Himalaya, fue el último país del mundo en legalizar la televisión\n• En el Mundial de 1998 se autorizaron pantallas gigantes de forma excepcional\n• En junio de 1999, al cumplir 25 años en el trono, el rey permitió la televisión e internet\n• Y avisó de que tenían ventajas y riesgos\n\n¿Vivirías sin pantallas? 👇\n\nFuentes: PBS Frontline, IPS, IDFA, Foreign Service Journal. Caricaturas y animaciones: G24.\n#butan #television #curiosidades #geografia #g24",
}
