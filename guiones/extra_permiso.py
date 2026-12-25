# «Sin la firma del marido, no»: la licencia marital
# Fuentes (25-12-2026, por el buscador): Orain (EITB), BOE (Ley 14/1975, de 2 de mayo), Wikipedia
#  viene del Código Civil de 1889; permiso para trabajar, abrir una cuenta, comprar bienes; el marido podía cobrar el sueldo de ella; abolida en mayo de 1975, con Franco vivo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
C = "conductora"
GUION = {
    "name": "extra_permiso",
    "cover_text": ["ESPAÑA, HASTA 1975", "SIN LA FIRMA", "DE TU MARIDO, NO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("ventanilla", "En el banco")],
             "lines": [L("Hasta mil novecientos setenta y cinco, una mujer casada no podía abrir una cuenta sin permiso de su marido.", ["1975,", "mujer", "cuenta", "marido."], "Hasta 1975, una mujer casada no podía abrir una cuenta sin permiso de su marido.")]},
    "stories": [
        story("lic", "España", [-3, 39.8, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Con permiso", who=C, titulo="PEDIR PERMISO", filas=[["Trabajar", .6], ["Tener cuenta", 1.4], ["Comprar un piso", 2.2]]), sc("ventanilla", "El día de cobro", at("lic2"), cartel="PAGOS")],
              [L("Se llamaba licencia marital. Hacía falta para trabajar, para tener una cuenta o para comprar algo suyo.", ["licencia", "marital.", "trabajar,", "cuenta", "comprar"], card=title("La licencia marital", "Fuente: Orain (EITB)", "HASTA 1975")),
               L("Y el marido hasta podía cobrar el sueldo de ella.", ["marido", "cobrar", "sueldo"], card=title("Hasta el sueldo de ella", "Fuente: Orain (EITB)", "HASTA 1975"))]),
        story("ori", "España", [-3.7, 39.6, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "De dónde venía", titulo="CÓDIGO CIVIL", sub="Año 1889", flags=["es"], sellos=[{"text": "MANDA ÉL", "t": 1.8}]), sc("atril", "Franco", at("ori2"), who="franco_mayor", fondo="es")],
              [L("La norma venía de lejos, de mil ochocientos ochenta y nueve.", ["norma", "1889."], "La norma venía de lejos, de 1889.", card=title("Una norma del siglo XIX", "Fuente: Orain (EITB)", "1889")),
               L("Pero Franco la mantuvo casi hasta el final.", ["Franco", "final."])]),
        story("fin", "España", [-3.7, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("ventanilla", "Mayo de 1975", ok=True, text="1975"), sc("periodico", "En el BOE", at("fin2"), titulo="YA NO HACE FALTA", sello="2 MAYO 1975", sello_t=1.4, tachar=False)],
              [L("Se quitó en mayo de mil novecientos setenta y cinco, seis meses antes de morir él.", ["mayo", "1975,", "6"], "Se quitó en mayo de 1975, 6 meses antes de morir él.", card=title("Adiós al permiso", "Fuente: BOE, Ley 14/1975", "2 MAY 1975")),
               L("O sea, que muchas de nuestras abuelas lo vivieron.", ["abuelas"])]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("ventanilla", "¿Te lo contaron en casa?")],
              [L("¿Te lo han contado en casa? Te leo en comentarios.", ["casa?", "comentarios."], card=title("¿Te lo han contado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✍️ Hasta 1975, una mujer casada no podía abrir una cuenta sin permiso de su marido.\n\n• Se llamaba licencia marital: hacía falta para trabajar, tener una cuenta o comprar algo suyo\n• El marido hasta podía cobrar el sueldo de ella\n• La norma venía de 1889, y el régimen la mantuvo casi hasta el final\n• Se quitó el 2 de mayo de 1975\n\n¿Te lo han contado en casa? 👇\n\nFuentes: BOE (Ley 14/1975), Orain (EITB). Caricaturas y animaciones: G24.\n#mujeres #franquismo #historiadeespaña #derechos #g24",
}
