# «¿Ganó Franco un millón a la quiniela?», mayo de 1967
# Fuentes (25-12-2026, por el buscador): El Español, El Debate, Infoplay, Wikipedia
#  12 aciertos en mayo de 1967; el relato popular dice 900.333 ptas; Loterías certifica 2.848 ptas (tercera categoría, 3.161 acertantes); jugaba con su médico, Vicente Gil
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F = "franco_mayor"
GUION = {
    "name": "extra_quiniela",
    "cover_text": ["ESPAÑA, 1967", "A FRANCO LE TOCÓ", "LA QUINIELA"],
    "cover_cast": [{"who": F, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.5, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("quiniela", "La quiniela de Franco")],
             "lines": [L("A Franco le tocó la quiniela. Lo que casi nadie cuenta bien es cuánto ganó.", ["Franco", "quiniela.", "cuánto", "ganó."])]},
    "stories": [
        story("jug", "Madrid", [-3.2, 39.8, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Cada semana", a=F, b="medico_es", na="FRANCO", nb="SU MÉDICO"), sc("quiniela", "Mayo de 1967", at("jug2"), sello="12 ACIERTOS")],
              [L("Le gustaba mucho el fútbol, y rellenaba quinielas con su médico.", ["fútbol,", "quinielas", "médico."], card=title("Franco jugaba a la quiniela", "Fuente: El Debate", "AÑOS 60")),
               L("Y en mayo de mil novecientos sesenta y siete, acertó doce resultados.", ["mayo", "1967,", "12", "resultados."], "Y en mayo de 1967, acertó 12 resultados.", card=title("Doce aciertos", "Fuente: El Español", "MAYO 1967"))]),
        story("mit", "Madrid", [-3.7, 39.6, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Lo que se cuenta", titulo="CASI UN MILLÓN", sello="¿SEGURO?", sello_t=3.4, tachar=False), sc("premio", "Lo que cobró", at("mit2"))],
              [L("Desde entonces se cuenta que ganó casi un millón de pesetas..", ["millón", "pesetas."], "Desde entonces se cuenta que ganó casi un millón de pesetas..", card=title("El premio que se cuenta", "Fuente: El Español", "900.333 PTAS")),
               L("Pero Loterías lo miró en sus papeles. Cobró dos mil ochocientas cuarenta y ocho pesetas.", ["Loterías", "papeles.", "2.848", "pesetas."], "Pero Loterías lo miró en sus papeles. Cobró 2.848 pesetas.", card=title("El premio de verdad", "Fuentes: Loterías · El Español", "2.848 PTAS"))]),
        story("fin", "España", [-3.7, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Muchos a la vez", who=F, titulo="ESA SEMANA", filas=[["12 aciertos", .6], ["3.161 ganadores", 2]])],
              [L("Es que esa semana, más de tres mil personas acertaron lo mismo que él.", ["3.000", "personas", "él."], "Es que esa semana, más de 3.000 personas acertaron lo mismo que él.", card=title("No fue el único", "Fuente: El Español", "3.161 GANADORES"))]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("quiniela", "¿Y a ti?")],
              [L("¿Te ha tocado alguna vez la quiniela? Te leo en comentarios.", ["quiniela?", "comentarios."], card=title("¿Te ha tocado alguna vez?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ A Franco le tocó la quiniela. Lo que casi nadie cuenta bien es cuánto ganó.\n\n• Rellenaba quinielas con su médico, y en mayo de 1967 acertó 12 resultados\n• Se cuenta que cobró 900.333 pesetas, casi un millón\n• Según Loterías, su premio fue de 2.848 pesetas: esa semana hubo 3.161 acertantes como él\n\n¿Te ha tocado alguna vez? 👇\n\nFuentes: El Español, El Debate, Infoplay. Caricaturas y animaciones: G24.\n#quiniela #franco #futbol #historiadeespaña #g24",
}
