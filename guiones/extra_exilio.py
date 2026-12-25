# «El otro Gobierno de España, que duró hasta 1977»: la República en el exilio
# Fuentes (25-12-2026, por el buscador): UNED (Espacio, Tiempo y Forma), Wikipedia, Dialnet, Colegio de México, SRE de México
#  instituciones reconstituidas en México en agosto de 1945; sede en París desde febrero de 1946; México cancela relaciones con ellos el 18-3-1977 y las establece con España el 28-3; disolución el 21-6-1977, tras las elecciones del 15-6; último presidente, José Maldonado
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAR, MAD, MEX = [2.35, 48.86], [-3.7, 40.42], [-99.13, 19.43]
J, F = "jose_maldonado", "franco_mayor"
GUION = {
    "name": "extra_exilio",
    "cover_text": ["HASTA 1977", "ESPAÑA TUVO", "DOS GOBIERNOS"],
    "cover_cast": [{"who": J, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "duda"}],
    "hook": {"cam": [0, 43, 1900], "drift": [0, 0, 1.12], "countries": ["es", "fr"], "pins": [pin(MAD, "MADRID", 0.3), pin(PAR, "PARÍS", .6)],
             "media": [sc("duo", "Los dos a la vez", a=F, b=J, na="Madrid", nb="París")],
             "lines": [L("Mientras Franco mandaba en España, había otro Gobierno español. Y duró hasta mil novecientos setenta y siete.", ["Franco", "otro", "Gobierno", "1977."], "Mientras Franco mandaba en España, había otro Gobierno español. Y duró hasta 1977.")]},
    "stories": [
        story("nac", "México", [-99, 21, 1900], ["mx"], [pin(MEX, "MÉXICO")],
              [sc("congreso", "México, agosto de 1945", who="juan_negrin", titulo="REPÚBLICA ESPAÑOLA"), sc("despacho", "Un Gobierno sin país", at("nac2"), who=J)],
              [L("Era el de la República, la que perdió la guerra. Se volvió a montar en México, en mil novecientos cuarenta y cinco.", ["República,", "México,", "1945."], "Era el de la República, la que perdió la guerra. Se volvió a montar en México, en 1945.", card=title("La República, desde fuera", "Fuente: Dialnet", "AGOSTO 1945")),
               L("Tenía presidente, ministros y bandera. Lo que no tenía era país.", ["presidente,", "ministros", "no", "país."])]),
        story("par", "París", [1, 44.6, 2200], ["fr", "es"], [pin(PAR, "PARÍS"), pin(MAD, "MADRID", .5)],
              [sc("despacho", "París, desde 1946", who=J, text="Sede en París")],
              [L("Luego se fue a París, y allí siguió treinta años, esperando volver.", ["París,", "30", "volver."], "Luego se fue a París, y allí siguió 30 años, esperando volver.", card=title("30 años en París", "Fuente: UNED", "DESDE 1946"))]),
        story("mex", "México", [-99, 21, 2000], ["mx"], [pin(MEX, "MÉXICO")],
              [sc("pergamino", "México dijo que no", titulo="MÉXICO", sub="Sin relaciones con Franco", flags=["mx"], sellos=[{"text": "NUNCA", "t": 1.4}])],
              [L("Casi todos los países acabaron tratando con Franco. México, nunca. Siguió con la República hasta el final.", ["Franco.", "México,", "nunca.", "República"], card=title("México nunca lo reconoció", "Fuente: El Colegio de México", "1945 – 1977"))]),
        story("fin", "París", [1, 44.6, 2200], ["fr", "es"], [pin(PAR, "PARÍS"), pin(MAD, "MADRID", .5)],
              [sc("periodico", "15 de junio de 1977", titulo="ESPAÑA VOTA", sello="15 JUNIO 1977", sello_t=1.2, tachar=False), sc("despacho", "Seis días después", at("fin2"), who=J, cierra=True, text="21 de junio de 1977")],
              [L("En junio de mil novecientos setenta y siete, España votó.", ["junio", "1977,", "votó."], "En junio de 1977, España votó.", card=title("España vuelve a votar", "Fuente: Wikipedia", "JUNIO 1977")),
               L("Seis días después cerraron la puerta. Dijeron que su misión había terminado.", ["6", "cerraron", "misión", "terminado."], "6 días después cerraron la puerta. Dijeron que su misión había terminado.")]),
        story("q", "París", [0, 43, 1900], ["es", "fr"], [pin(MAD, "MADRID"), pin(PAR, "PARÍS", .3)],
              [sc("duo", "¿Lo sabías?", a=F, b=J, na="Madrid", nb="París")],
              [L("¿Sabías que hubo dos? Te leo en comentarios.", ["2?", "comentarios."], "¿Sabías que hubo 2? Te leo en comentarios.", card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "🏛️ Mientras Franco mandaba en España, había otro Gobierno español. Y duró hasta 1977.\n\n• Las instituciones de la República se reconstituyeron en México en agosto de 1945, y desde 1946 tuvieron su sede en París\n• México nunca reconoció a Franco y mantuvo relaciones con ellos hasta marzo de 1977\n• El 21 de junio de 1977, seis días después de las primeras elecciones, se disolvió. Su último presidente fue José Maldonado\n\n¿Lo sabías? 👇\n\nFuentes: UNED, El Colegio de México, Dialnet, Wikipedia. Caricaturas y animaciones: G24.\n#republica #exilio #franco #historiadeespaña #g24",
}
