# «Franco se saltó al padre»: don Juan y Juan Carlos, 1945-1977
# Fuentes (25-12-2026, por el buscador): El Independiente, CIDOB, Fundación Juan March (prensa), El Debate, Público
#  reunión en el Azor: 25-08-1948; Juan Carlos llega con 10 años; designado el 22-07-1969; seis meses sin hablarse; rey el 22-11-1975;
#  don Juan renuncia el 14-05-1977
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, SS, EST = [-3.7, 40.42], [-1.98, 43.32], [-9.4, 38.7]
FR, PA, HI = "franco_mayor", "don_juan", "juan_carlos_69"
SALTO = dict(a=PA, b=HI, na="DON JUAN, EL PADRE", nb="JUAN CARLOS, EL HIJO")
GUION = {
    "name": "extra_heredero",
    "cover_text": ["FRANCO ELIGIÓ REY", "Y SE SALTÓ", "AL PADRE"],
    "cover_cast": [{"who": PA, "x": 210, "gest": "brazos"}, {"who": FR, "x": 540, "gest": "senala"}, {"who": HI, "x": 870, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40.2, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("salto", "La corona que saltó", t0=2.0, **SALTO)],
             "lines": [L("Franco eligió quién sería el rey de España. Y se saltó al padre para poner al hijo.", ["Franco", "rey", "saltó", "padre", "hijo."])]},
    "stories": [
        story("pad", "Estoril, Portugal", [-6, 40, 2700], ["es", "pt"], [pin(EST, "ESTORIL"), pin(MAD, "MADRID", 0.4)],
              [sc("atril", "Don Juan de Borbón", who=PA, fondo="es")],
              [L("El heredero era don Juan de Borbón, hijo del último rey. Vivía en Portugal y se llevaba mal con Franco.", ["heredero", "Juan", "Borbón,", "Portugal", "mal", "Franco."], card=title("El heredero, fuera de España", "Fuentes: CIDOB · Público", "AÑOS 40"))],
              [who(PA, at("pad1", "Juan"), "Don Juan de Borbón", "Hijo de Alfonso XIII", "der", "explica")]),
        story("bar", "San Sebastián", [-4, 41, 3000], ["es"], [pin(SS, "SAN SEBASTIÁN"), pin(MAD, "MADRID", 0.5)],
              [sc("barcos", "Una cita en el mar", flag="es"), sc("duo", "El trato de 1948", at("bar2"), a=FR, b=PA, na="Franco", nb="Don Juan")],
              [L("En mil novecientos cuarenta y ocho se vieron en un barco.", ["1948", "barco."], "En 1948 se vieron en un barco.", card=title("El trato: el niño estudia aquí", "Fuentes: Fundación Juan March · CIDOB", "AGO 1948")),
               L("Acordaron que su hijo Juan Carlos, de diez años, estudiara en España.", ["Juan", "Carlos,", "10", "España."], "Acordaron que su hijo Juan Carlos, de 10 años, estudiara en España.")]),
        story("eli", "Madrid", [-3.7, 40, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco anuncia su elección", who=FR, fondo="es"), sc("salto", "Del padre al hijo", at("eli2"), t0=.5, **SALTO)],
              [L("Veintiún años después, Franco anunció quién mandaría tras él.", ["21", "Franco", "mandaría"], "21 años después, Franco anunció quién mandaría tras él.", card=title("Sucesor «a título de rey»", "Fuente: El Independiente", "22 JUL 1969")),
               L("El padre, no. El hijo. Estuvieron seis meses sin hablarse.", ["padre,", "hijo.", "6", "hablarse."], "El padre, no. El hijo. Estuvieron 6 meses sin hablarse.")],
              [who(FR, at("eli1", "Franco"), "Francisco Franco", "Dictador de España", "der", "senala", until=at("eli2"))]),
        story("fin", "Madrid", [-3.7, 40.2, 2600], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "El nuevo rey, 1975", who="juan_carlos", fondo="es"), sc("periodico", "Las elecciones de 1977", at("fin2"), titulo="ESPAÑA VOTA", sello="1977", tachar=False)],
              [L("Franco murió en mil novecientos setenta y cinco y Juan Carlos fue rey.", ["1975", "Juan", "Carlos", "rey."], "Franco murió en 1975 y Juan Carlos fue rey.", card=title("Del dictador a las urnas", "Fuentes: CIDOB · El Debate", "1975 – 1977")),
               L("Pero no siguió su plan. Dos años después, España votó.", ["no", "plan.", "2", "votó."], "Pero no siguió su plan. 2 años después, España votó.")]),
        story("q", "España", [-3.7, 40.2, 2000], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("salto", "La corona que saltó", t0=.8, **SALTO)],
              [L("Si fueras el padre, ¿se lo habrías perdonado? Te leo en comentarios.", ["padre,", "perdonado?", "comentarios."], card=title("¿Se lo habrías perdonado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 Franco eligió quién sería el rey de España. Y se saltó al padre para poner al hijo.\n\n• El heredero era don Juan de Borbón, hijo de Alfonso XIII\n• En 1948, Franco y él acordaron en un barco que Juan Carlos, de 10 años, estudiara en España\n• El 22 de julio de 1969 Franco nombró sucesor al hijo. Padre e hijo estuvieron seis meses sin hablarse\n• Juan Carlos fue rey en 1975 y en 1977 hubo elecciones\n\n¿Se lo habrías perdonado? 👇\n\nFuentes: El Independiente, CIDOB, Fundación Juan March, El Debate, Público. Caricaturas y animaciones: G24.\n#franco #historiadeespaña #juancarlos #transicion #g24",
}
