# «Franco prohibió a Hemingway. Y luego lo recibió»
# Fuentes (26-12-2026, por el buscador): Ayuntamiento de Pamplona, sanfermin.com, Rebelión, El Independiente
#  persona non grata; libros censurados; vuelve en 1953 por Irún, con Mary Welsh; San Fermín tras 22 años; en 1953 España pacta con EE. UU.; Nobel en 1954
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAM, IRU = [-1.64, 42.82], [-1.79, 43.34]
E, F, G = "ernest_hemingway", "franco_1940", "guardia_civil"
GUION = {
    "name": "extra_hemingway",
    "cover_text": ["PAMPLONA, 1953", "HEMINGWAY", "VUELVE A LA ESPAÑA DE FRANCO"],
    "cover_cast": [{"who": E, "x": 300, "gest": "saluda"}, {"who": F, "x": 780, "gest": "quieto"}],
    "hook": {"cam": [-3, 41, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAM, "PAMPLONA", 0.3)],
             "media": [sc("encierro", "Pamplona", who=E)],
             "lines": [L("El escritor que hizo famosos los Sanfermines tenía prohibida España.", ["escritor", "Sanfermines", "prohibida", "España."])]},
    "stories": [
        story("que", "España", [-3, 41, 2600], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("atril", "Ernest Hemingway", who=E, fondo="liso"), sc("duo", "Enemigos", at("que2"), a=E, b=F, na="Hemingway", nb="Franco")],
              [L("Era Hemingway. En la guerra civil se puso del lado de la República.", ["Hemingway.", "guerra", "República."], card=title("Un escritor incómodo", "Fuente: Ayto. de Pamplona", "ERNEST HEMINGWAY")),
               L("Franco ganó. Y él pasó a ser persona no grata, con sus libros censurados.", ["Franco", "persona", "grata,", "censurados."])]),
        story("vue", "España", [-3, 41.5, 2700], ["es", "fr"], [pin(IRU, "IRÚN")],
              [sc("duo", "La frontera de Irún", a=E, b=G, na="Hemingway", nb="Guardia"), sc("encierro", "San Fermín, 1953", at("vue2"), text="22 años después")],
              [L("En mil novecientos cincuenta y tres se plantó en la frontera de Irún. Y para su sorpresa, lo dejaron pasar.", ["1953", "Irún.", "sorpresa,", "pasar."], "En 1953 se plantó en la frontera de Irún. Y para su sorpresa, lo dejaron pasar.", card=title("Cruza por Irún", "Fuente: Rebelión", "1953")),
               L("Volvió a los Sanfermines veintidós años después.", ["Sanfermines", "22", "después."], "Volvió a los Sanfermines 22 años después.")]),
        story("por", "España", [-3, 41, 2600], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("lista", "¿Por qué lo dejaron?", who=F, titulo="1953", filas=[["Pacto con EE. UU.", .6], ["Hay que caer bien", 2.4]])],
              [L("Ese año Franco firmaba un pacto con Estados Unidos. No era momento de echar a un americano famoso.", ["Franco", "pacto", "Estados", "Unidos.", "famoso."], card=title("No era el momento", "Fuente: El Independiente", "EL PACTO CON EE. UU."))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("encierro", "¿Has corrido alguna vez?")],
              [L("¿Tú correrías delante de un toro? Te leo en comentarios.", ["correrías", "toro?", "comentarios."], card=title("¿Tú correrías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐂 El escritor que hizo famosos los Sanfermines tenía prohibida España.\n\n• Ernest Hemingway apoyó a la República en la guerra civil. Después fue persona no grata y sus libros se censuraron\n• En 1953 cruzó la frontera por Irún, y le sorprendió que no le pusieran problemas\n• Volvió a los Sanfermines 22 años después\n• Ese mismo año, España firmó los pactos con Estados Unidos\n\n¿Tú correrías delante de un toro? 👇\n\nFuentes: Ayuntamiento de Pamplona, sanfermin.com, Rebelión, El Independiente. Caricaturas y animaciones: G24.\n#hemingway #sanfermin #pamplona #historiadeespaña #g24",
}
