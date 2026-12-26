# «La gran fuga de las cárceles de Franco»
# Fuentes (26-12-2026, por el buscador): Público, Noticias de Navarra, Universidad Pública de Navarra (Fondo Memoria), El Independiente
#  Fuerte de San Cristóbal (Ezkaba), Pamplona, 22-5-1938; 795 fugados; a la hora de la cena; tres llegaron a Francia; más de 200 muertos (se dice sin animar)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAM = [-1.65, 42.85]
C = "conductora"
GUION = {
    "name": "extra_ezkaba",
    "cover_text": ["NAVARRA, 1938", "SE ESCAPARON 795", "A FRANCIA LLEGARON 3"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-2, 42, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAM, "PAMPLONA", 0.3)],
             "media": [sc("fuerte59", "Fuerte de San Cristóbal", luces=1)],
             "lines": [L("Una noche se escaparon setecientos noventa y cinco presos de Franco. A Francia llegaron tres.", ["795", "presos", "Franco.", "Francia", "tres."], "Una noche se escaparon 795 presos de Franco. A Francia llegaron tres.")]},
    "stories": [
        story("que", "España", [-2, 41.5, 3000], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("fuerte59", "Mayo de 1938", text="Una cárcel en un monte")],
              [L("Fue en mayo de mil novecientos treinta y ocho, en un fuerte encima de Pamplona. Dentro vivían amontonados.", ["mayo", "1938,", "fuerte", "Pamplona.", "amontonados."], "Fue en mayo de 1938, en un fuerte encima de Pamplona. Dentro vivían amontonados.", card=title("Un fuerte hecho cárcel", "Fuente: Público", "22 DE MAYO DE 1938"))]),
        story("pla", "España", [-2, 41.5, 3000], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("lista", "El plan", who=C, titulo="LA FUGA", filas=[["30 lo preparan", .5], ["A la hora de cenar", 1.8], ["Desarman a los guardias", 3.0]]), sc("fuerte59", "Monte abajo", at("pla2"), luces=1)],
              [L("Unos treinta lo prepararon en secreto. A la hora de la cena, desarmaron a los guardias.", ["treinta", "secreto.", "cena,", "guardias."], card=title("A la hora de la cena", "Fuente: Noticias de Navarra", "EL PLAN")),
               L("Y casi ochocientos hombres salieron corriendo monte abajo, de noche.", ["ochocientos", "hombres", "monte", "noche."])]),
        story("fra", "España", [-1.5, 42.5, 3000], ["es", "fr"], [pin(PAM, "PAMPLONA")],
              [sc("fuerte59", "Hacia la frontera", francia=1)],
              [L("Francia estaba a unos cincuenta kilómetros. Tenían que cruzar los montes a pie, con los soldados detrás.", ["Francia", "cincuenta", "montes", "pie,", "soldados"], card=title("A pie por los montes", "Fuente: Escapada Rural", "CAMINO DE FRANCIA"))]),
        story("fin", "España", [-1.5, 42.5, 3000], ["es", "fr"], [pin(PAM, "PAMPLONA")],
              [sc("fuerte59", "Los tres que llegaron", francia=1, text="Solo tres cruzaron", bajo=1)],
              [L("A más de doscientos los mataron. A casi todos los demás los volvieron a encerrar.", ["doscientos", "mataron.", "demás", "encerrar."], card=title("Más de 200 muertos", "Fuente: Noticias de Navarra", "LA PERSECUCIÓN"))]),
        story("q", "España", [-2, 42, 2400], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("fuerte59", "¿Lo sabías?")],
              [L("¿Conocías esta fuga? Te leo en comentarios.", ["fuga?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌙 Una noche se escaparon 795 presos de Franco. A Francia llegaron tres.\n\n• Fue el 22 de mayo de 1938, en el fuerte de San Cristóbal (Ezkaba), una cárcel en un monte junto a Pamplona\n• Unos treinta presos la prepararon en secreto. A la hora de la cena desarmaron a los guardias\n• Los persiguieron por los montes. Más de 200 fugados murieron y a la mayoría de los demás los volvieron a encerrar\n• Según el registro de la prisión, solo tres llegaron a Francia: Jovino Fernández, Valentín Lorenzo y José Marinero\n\n¿Conocías esta fuga? 👇\n\nFuentes: Público, Noticias de Navarra, Universidad Pública de Navarra. Animaciones: G24.\n#ezkaba #navarra #memoria #historiadeespaña #g24",
}
