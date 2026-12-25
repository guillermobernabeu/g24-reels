# «La ruleta trucada que inventó una palabra»
# Fuentes (25-12-2026, por el buscador): RAE (Diccionario panhispánico de dudas), Congreso de los Diputados, Wikipedia (Straperlo), Público, Museo del Ferrocarril
#  Strauss y Perlowitz; sobornos a políticos del Partido Radical; escándalo en las Cortes, octubre de 1935; racionamiento de mayo de 1939 a 1952; aceite 3,75 ptas con cartilla y 30 de estraperlo (Público)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, SS = [-3.7, 40.42], [-1.98, 43.32]
C, LE = "crupier", "alejandro_lerroux"
GUION = {
    "name": "extra_estraperlo",
    "cover_text": ["LA RULETA TRUCADA", "ESTRAPERLO", "DE DÓNDE VIENE LA PALABRA"],
    "cover_cast": [{"who": C, "x": 300, "gest": "brazos"}, {"who": LE, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(SS, "SAN SEBASTIÁN", 0.3)],
             "media": [sc("ruleta", "La ruleta Straperlo", truco=2.4)],
             "lines": [L("La palabra estraperlo viene de una ruleta trucada que hundió a un gobierno.", ["estraperlo", "ruleta", "trucada", "gobierno."])]},
    "stories": [
        story("rul", "San Sebastián", [-3, 41, 3200], ["es"], [pin(SS, "SAN SEBASTIÁN"), pin(MAD, "MADRID", 0.5)],
              [sc("ruleta", "Un negocio redondo", who=C), sc("pergamino", "De dos apellidos, una palabra", at("rul2"), titulo="STRAPERLO", sub="Strauss + Perlowitz", flags=["es"], sellos=[{"text": "RULETA", "t": 1.8}])],
              [L("En los años treinta, dos socios extranjeros quisieron meter su ruleta en los casinos de España.", ["30,", "socios", "ruleta", "casinos"], "En los años 30, dos socios extranjeros quisieron meter su ruleta en los casinos de España.", card=title("Una ruleta con truco", "Fuentes: RAE · Congreso de los Diputados", "1934")),
               L("Se llamaban Strauss y Perlowitz. Juntaron sus nombres y salió Straperlo.", ["Strauss", "Perlowitz.", "Straperlo."])]),
        story("esc", "Madrid", [-3.7, 39.6, 3100], ["es"], [pin(MAD, "MADRID")],
              [sc("ruleta", "El truco", who=C, truco=.9), sc("periodico", "El escándalo", at("esc2"), titulo="SOBORNOS EN MADRID", sello="1935", tachar=False)],
              [L("Estaba trucada. Y para que la dejaran funcionar, pagaron sobornos a políticos.", ["trucada.", "sobornos", "políticos."], card=title("Sobornos para dejarla girar", "Fuentes: Congreso de los Diputados · Wikipedia", "1935")),
               L("El escándalo salpicó a Lerroux, y ayudó a tumbar su gobierno.", ["escándalo", "Lerroux,", "tumbar", "gobierno."])],
              [who(LE, at("esc2"), "Alejandro Lerroux", "Presidente del Gobierno en 1935", "der", "brazos")]),
        story("ham", "España", [-3.7, 39.6, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "La cartilla", who="conductora", titulo="RACIONAMIENTO", filas=[["Pan", .8], ["Aceite", 1.5], ["Azúcar", 2.2]]), sc("nomina", "El litro de aceite", at("ham2"), who="conductora", titulo="ACEITE", antes="Cartilla", de=3.75, a=30, dec=2, unit="ptas", nota="El litro, a escondidas", bueno=False)],
              [L("Luego vino la posguerra: hambre, y la comida, contada con una cartilla.", ["posguerra:", "hambre,", "cartilla."], card=title("La comida, con cartilla", "Fuente: Museo del Ferrocarril", "1939 – 1952")),
               L("Quien podía compraba a escondidas. El aceite costaba ocho veces más.", ["escondidas.", "aceite", "8", "más."], "Quien podía compraba a escondidas. El aceite costaba 8 veces más.", card=title("El mercado negro", "Fuente: Público", "POSGUERRA"))]),
        story("fin", "España", [-3.7, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "La palabra que se quedó", titulo="ESTRAPERLO", sub="Comercio ilegal", flags=["es"], sellos=[{"text": "HASTA 1952", "t": 2.6}])],
              [L("A eso la gente lo llamó estraperlo, y duró hasta mil novecientos cincuenta y dos.", ["estraperlo,", "1952."], "A eso la gente lo llamó estraperlo, y duró hasta 1952.", card=title("De una ruleta al mercado negro", "Fuentes: RAE · Museo del Ferrocarril", "1952"))]),
        story("q", "España", [-3.7, 40, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("ruleta", "Straperlo", truco=1.5)],
              [L("¿Te contaban en casa historias del estraperlo? Te leo en comentarios.", ["casa", "estraperlo?", "comentarios."], card=title("¿Te lo contaban en casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎰 La palabra «estraperlo» viene de una ruleta trucada que hundió a un gobierno.\n\n• Strauss y Perlowitz juntaron sus apellidos: Straperlo\n• Pagaron sobornos a políticos y el escándalo de 1935 ayudó a tumbar al gobierno de Lerroux\n• En la posguerra, el aceite costaba 3,75 pesetas con cartilla y 30 a escondidas\n• A ese mercado negro la gente lo llamó estraperlo\n\n¿Te contaban historias en casa? 👇\n\nFuentes: RAE, Congreso de los Diputados, Wikipedia, Público, Museo del Ferrocarril. Caricaturas y animaciones: G24.\n#estraperlo #historiadeespaña #posguerra #curiosidades #g24",
}
