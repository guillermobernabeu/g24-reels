# «Las noticias obligatorias de Franco»: el NO-DO
# Fuentes (25-12-2026, por el buscador): Filmhistoria (Univ. de Barcelona), Cuadernos de Documentación Multimedia (UCM), Wikipedia, RTVE/Filmoteca Española
#  primera proyección: 4-01-1943; obligatorio en todos los cines hasta 1975 (otra fuente, 1976: se dice «más de treinta años»); producción hasta 1981; monopolio; Franco, 27 noticias de media al año (1943-1975); archivo digitalizado en rtve.es
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F = "franco_mayor"
PRESA = {"scene": "atril", "who": F, "fondo": "es"}
GUION = {
    "name": "extra_nodo",
    "cover_text": ["ESPAÑA, 1943", "NOTICIAS", "OBLIGATORIAS EN EL CINE"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("cine", "Un cine en España", titulo="NO-DO", sub="Noticiario")],
             "lines": [L("Durante más de treinta años, ir al cine en España era ver a Franco antes de la película.", ["30", "años,", "cine", "España", "Franco", "película."], "Durante más de 30 años, ir al cine en España era ver a Franco antes de la película.")]},
    "stories": [
        story("obl", "Madrid", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "4 de enero de 1943", titulo="NO-DO", sub="Primera proyección"), sc("pergamino", "Los demás, prohibidos", at("obl2"), titulo="OTROS NOTICIARIOS", sub="Cines de España", flags=["es", "es"], sellos=[{"text": "PROHIBIDO", "t": 1.4}])],
              [L("Se llamaba NODO, empezó en mil novecientos cuarenta y tres y era obligatorio en todos los cines.", ["NO-DO,", "1943", "obligatorio", "cines."], "Se llamaba NO-DO, empezó en 1943 y era obligatorio en todos los cines.", card=title("Obligatorio en todos los cines", "Fuentes: Filmhistoria · Univ. Complutense", "1943")),
               L("No se podía proyectar ningún otro noticiario.", ["ningún", "otro", "noticiario."])]),
        story("fra", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "El protagonista", peli=PRESA, text="Unas 27 noticias al año"), sc("presa", "Pantanos y más pantanos", at("fra2"))],
              [L("Franco salía, de media, en veintisiete noticias al año.", ["Franco", "27", "noticias", "año."], "Franco salía, de media, en 27 noticias al año.", card=title("Franco, el protagonista", "Fuente: Wikipedia, NO-DO", "1943 – 1975")),
               L("Sobre todo inaugurando obras. Por eso lo recordamos con tantos pantanos.", ["inaugurando", "obras.", "pantanos."])]),
        story("fin", "España", [-3.7, 39.4, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "Las últimas noticias", titulo="FIN", sub="1981"), sc("cine", "Hoy, en internet", at("fin2"), titulo="RTVE.ES", sub="Todo el archivo")],
              [L("Dejó de ser obligatorio en los años setenta, y en mil novecientos ochenta y uno se acabó.", ["obligatorio", "70,", "1981", "acabó."], "Dejó de ser obligatorio en los años 70, y en 1981 se acabó.", card=title("El fin del NO-DO", "Fuentes: Filmhistoria · RTVE", "1981")),
               L("Hoy puedes verlo entero en la web de Televisión Española.", ["entero", "web", "Televisión"])]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "¿Quién lo vio?", titulo="NO-DO", sub="Noticiario")],
              [L("¿Alguien de tu familia lo recuerda? Te leo en comentarios.", ["familia", "recuerda?", "comentarios."], card=title("¿Quién lo recuerda en tu casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Durante más de 30 años, ir al cine en España era ver a Franco antes de la película.\n\n• El NO-DO empezó en 1943 y era obligatorio en todos los cines\n• No se podía proyectar ningún otro noticiario\n• Franco salía de media en 27 noticias al año, sobre todo inaugurando obras\n• Se acabó en 1981, y hoy está entero en la web de RTVE\n\n¿Alguien de tu familia lo recuerda? 👇\n\nFuentes: Filmhistoria (Universidad de Barcelona), Universidad Complutense, Wikipedia, RTVE. Caricaturas y animaciones: G24.\n#nodo #franco #historiadeespaña #cine #g24",
}
