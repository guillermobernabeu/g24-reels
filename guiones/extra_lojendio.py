# «El embajador de Franco que le montó un pollo a Fidel Castro en directo»: La Habana, 20-1-1960
# Fuentes (25-12-2026, por el buscador): El Independiente, CubaNet, FRUS (Departamento de Estado), ABC (1975), About Basque Country
#  irrumpió en el estudio en pleno discurso; 24 horas para irse; las relaciones no se rompieron, quedaron sin embajadores hasta los años setenta
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HAB, MAD = [-82.37, 23.11], [-3.7, 40.42]
C, J, F = "fidel_castro", "lojendio", "franco_mayor"
GUION = {
    "name": "extra_lojendio",
    "cover_text": ["LA HABANA, 1960", "SE COLÓ EN LA TELE", "A GRITARLE A FIDEL"],
    "cover_cast": [{"who": C, "x": 300, "gest": "explica"}, {"who": J, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-82, 24.5, 1500], "drift": [0, 0, 1.1], "countries": ["cu"], "pins": [pin(HAB, "LA HABANA", 0.3)],
             "media": [sc("plato", "La Habana, 1960", who=C, entra=J)],
             "lines": [L("El embajador de Franco se coló en la tele, en directo, para gritarle a Fidel Castro.", ["embajador", "Franco", "directo,", "Fidel", "Castro."])]},
    "stories": [
        story("pro", "Cuba", [-82, 25, 1700], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("plato", "20 de enero de 1960", who=C), sc("tele", "En la embajada", at("pro2"), peli=dict(scene="plato", who=C))],
              [L("Enero de mil novecientos sesenta. Castro lleva un año en el poder, y habla por televisión.", ["1960.", "Castro", "poder,", "televisión."], "Enero de 1960. Castro lleva 1 año en el poder, y habla por televisión.", card=title("Castro, en directo", "Fuente: El Independiente", "20 ENE 1960")),
               L("Critica a la embajada española. Y el embajador lo está oyendo.", ["embajada", "española.", "oyendo."])]),
        story("ent", "Cuba", [-82, 25, 1800], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("plato", "La interrupción", who=C, entra=J), sc("duo", "Cara a cara", at("ent2"), a=C, b=J, na="Fidel Castro", nb="Lojendio")],
              [L("Se llamaba Juan Pablo de Lojendio. Se fue al estudio, entró, y pidió la palabra a voces.", ["Lojendio.", "estudio,", "voces."], card=title("Entró en pleno discurso", "Fuentes: El Independiente · CubaNet", "EN DIRECTO")),
               L("Se montó tal lío, que lo tuvieron que sacar de allí.", ["lío,", "sacar"])]),
        story("exp", "Cuba", [-82, 25, 1700], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("pergamino", "La respuesta", titulo="EXPULSADO", sub="Embajador de España", flags=["cu"], sellos=[{"text": "24 HORAS", "t": 1.4}])],
              [L("Castro le dio veinticuatro horas para irse de Cuba.", ["Castro", "24", "horas", "Cuba."], "Castro le dio 24 horas para irse de Cuba.", card=title("24 horas para irse", "Fuente: Departamento de Estado", "21 ENE 1960"))]),
        story("esp", "España", [-3.7, 39.4, 2600], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Francisco Franco", who=F), sc("duo", "Sin romper del todo", at("esp2"), a=F, b=C, na="Franco", nb="Castro")],
              [L("Y ahora lo raro. Franco, tan anticomunista, no rompió con él.", ["raro.", "Franco,", "anticomunista,", "no"], card=title("Franco no rompió con Cuba", "Fuentes: CubaNet · ABC", "MADRID")),
               L("Los dos países siguieron hablándose, aunque sin embajadores, hasta los años setenta.", ["2", "embajadores,", "70."], "Los 2 países siguieron hablándose, aunque sin embajadores, hasta los años 70.")]),
        story("q", "Cuba", [-82, 24.5, 1500], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("plato", "La Habana, 1960", who=C, entra=J)],
              [L("¿Hizo bien el embajador? Te leo en comentarios.", ["bien", "embajador?", "comentarios."], card=title("¿Hizo bien?", "G24"))], drift=(0, 0, 1.05)),
    ],
    "post": "📺 El embajador de Franco se coló en la tele, en directo, para gritarle a Fidel Castro.\n\n• La Habana, 20 de enero de 1960: Castro hablaba por televisión y criticaba a la embajada española\n• Juan Pablo de Lojendio se presentó en el estudio y lo interrumpió en pleno discurso\n• Castro le dio 24 horas para salir del país\n• Pero Franco no rompió con Cuba: las relaciones siguieron, sin embajadores, hasta los años 70\n\n¿Hizo bien? 👇\n\nFuentes: El Independiente, CubaNet, Departamento de Estado de EE. UU., ABC. Caricaturas y animaciones: G24.\n#cuba #fidelcastro #franco #historia #g24",
}
