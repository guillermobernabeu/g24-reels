# «Franco escribía en el periódico con nombre falso»
# Fuentes (26-12-2026, por el buscador): Universidad de Zaragoza (bibliografía), El Mirón de Soria, UNED (museo de la masonería), Redalyc
#  seudónimo Jakim Boor; artículos en Arriba; libro «Masonería», 1952; hermano Ramón, masón; represión de la masonería
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, R = "franco_1940", "ramon_franco"
GUION = {
    "name": "extra_boor",
    "cover_text": ["¿QUIÉN ERA J. BOOR?", "FRANCO ESCRIBÍA", "CON NOMBRE FALSO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("periodico", "Un tal Jakim Boor", titulo="EL PELIGRO MASÓN", tachar=0, sello="FIRMA: J. BOOR", sello_t=1.0)],
             "lines": [L("Un misterioso periodista escribía contra los masones. Era Franco, con nombre falso.", ["misterioso", "masones.", "Franco,", "falso."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pasaporte", "¿Quién es Jakim Boor?", who=F, text="Nombre: Jakim Boor")],
              [L("Firmaba como Jakim Boor, en el diario Arriba, el periódico del régimen.", ["Jakim", "Boor,", "Arriba,", "régimen."], card=title("El señor Boor", "Fuente: Universidad de Zaragoza", "DIARIO «ARRIBA»"))]),
        story("obs", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Según Boor", who=F, titulo="¿LA CULPA?", filas=[["Los masones", .5], ["Los comunistas", 1.6], ["Y el extranjero", 2.7]]), sc("duo", "En su propia casa", at("obs2"), a=R, b=F, na="Ramón, masón", nb="Francisco")],
              [L("Estaba obsesionado. Para él, los masones tenían la culpa de casi todos los males de España.", ["obsesionado.", "masones", "culpa", "España."], card=title("Una obsesión", "Fuente: UNED", "CONTRA LOS MASONES")),
               L("Y resulta que su hermano Ramón había sido masón.", ["hermano", "Ramón", "masón."])]),
        story("lib", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("libro", "Madrid, 1952", titulo="MASONERÍA", sub="J. Boor, 1952")],
              [L("En mil novecientos cincuenta y dos juntó los artículos en un libro. También con el nombre falso.", ["1952", "artículos", "libro.", "falso."], "En 1952 juntó los artículos en un libro. También con el nombre falso.", card=title("Hasta publicó un libro", "Fuente: Universidad de Zaragoza", "1952"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "¿Lo sabías?", titulo="FIRMA: JAKIM BOOR", tachar=0, sello="¡ERA FRANCO!", sello_t=.7)],
              [L("¿Sabías que el autor era él? Te leo en comentarios.", ["autor", "él?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✍️ Un misterioso periodista escribía contra los masones. Era Franco, con nombre falso.\n\n• Firmaba como Jakim Boor en el diario Arriba, el periódico del régimen\n• En 1952 aquellos artículos se reunieron en el libro «Masonería»\n• Su régimen persiguió con dureza a los masones\n• Su propio hermano Ramón había sido masón\n\n¿Lo sabías? 👇\n\nFuentes: Universidad de Zaragoza, UNED (museo de historia de la masonería), El Mirón de Soria. Caricaturas y animaciones: G24.\n#franco #masoneria #prensa #historiadeespaña #g24",
}
