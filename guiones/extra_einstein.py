# «Einstein vino a España y no lo entendió casi nadie»: la gira de 1923
# Fuentes (26-12-2026, por el buscador): Xataka, El Debate, El Cronista, Einstein Papers (Princeton), DIPC
#  Barcelona 22-2, Madrid 1-3, Zaragoza 12-3; nadie en la estación, pensión en la Rambla; Alfonso XIII presidió la sesión de la Academia; la anécdota de la castañera la cuenta Glick sin poder confirmarla
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BC, MA, ZA = [2.17, 41.38], [-3.7, 40.42], [-0.88, 41.65]
A = "albert_einstein"
GUION = {
    "name": "extra_einstein",
    "cover_text": ["ESPAÑA, 1923", "EINSTEIN DE GIRA", "Y NADIE LO ENTENDÍA"],
    "cover_cast": [{"who": A, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-2, 40.5, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("aula98", "La gran conferencia")],
             "lines": [L("Einstein vino de gira por España. Y no lo entendió casi nadie.", ["Einstein", "gira", "España.", "nadie."])]},
    "stories": [
        story("que", "Barcelona", [-1, 41, 2300], ["es"], [pin(BC, "BARCELONA")],
              [sc("atril", "Febrero de 1923", who=A, fondo="liso")],
              [L("Llegó a Barcelona en mil novecientos veintitrés. Olvidó avisar de la hora, y nadie fue a buscarlo. Durmió en una pensión.", ["Barcelona", "1923.", "nadie", "pensión."], "Llegó a Barcelona en 1923. Olvidó avisar de la hora, y nadie fue a buscarlo. Durmió en una pensión.", card=title("Nadie en la estación", "Fuente: El Debate", "22 DE FEBRERO DE 1923"))]),
        story("mad", "Madrid", [-2, 40.5, 2300], ["es"], [pin(MA, "MADRID"), pin(BC, "BARCELONA"), pin(ZA, "ZARAGOZA", 2.0)],
              [sc("duo", "Con el rey", a=A, b="alfonso_xiii", na="Einstein", nb="Alfonso XIII")],
              [L("En Madrid lo recibió el rey, y lo llevaban de fiesta en fiesta.", ["Madrid", "rey,", "fiesta"], card=title("Una estrella en Madrid", "Fuentes: Einstein Papers · Xataka", "MARZO DE 1923"))]),
        story("cas", "Madrid", [-3, 40.5, 2500], ["es"], [pin(MA, "MADRID")],
              [sc("castanera98", "La anécdota", dice=["¡Viva el inventor", "del automóvil!"])],
              [L("Cuentan que una castañera lo reconoció por la calle, y le gritó: ¡viva el inventor del automóvil!", ["castañera", "reconoció", "inventor", "automóvil!"], card=title("La castañera de Madrid", "Fuente: Xataka (sin confirmar)", "SE CUENTA QUE…"))]),
        story("q", "España", [-2, 40.5, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("aula98", "¿Y tú?")],
              [L("¿Tú entiendes la relatividad? Te leo en comentarios.", ["relatividad?", "comentarios."], card=title("¿Tú la entiendes?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧠 Einstein vino de gira por España. Y no lo entendió casi nadie.\n\n• Llegó a Barcelona el 22 de febrero de 1923. No avisó de la hora y nadie fue a recibirlo\n• Pasó por Barcelona, Madrid y Zaragoza\n• En Madrid fue nombrado académico ante Alfonso XIII y doctor honoris causa\n• La anécdota de la castañera es famosa, pero los historiadores no la han podido confirmar\n\n¿Tú entiendes la relatividad? 👇\n\nFuentes: Xataka, El Debate, Einstein Papers (Princeton), DIPC. Caricaturas y animaciones: G24.\n#einstein #madrid #barcelona #historiadeespaña #g24",
}
