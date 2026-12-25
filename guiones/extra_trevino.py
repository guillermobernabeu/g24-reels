# «El trozo de Burgos que está dentro de Álava»: el enclave de Treviño
# Fuentes (25-12-2026, por el buscador): Wikipedia (Treviño, Treviño enclave dispute), Wikiwand
#  rodeado por completo de Álava; municipios Condado de Treviño y La Puebla de Arganzón; señorío de los Manrique de Lara; se mantuvo en la división de 1833; servicios en Vitoria; varios intentos de pasar a Álava
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TRE, BUR, VIT = [-2.75, 42.73], [-3.7, 42.34], [-2.67, 42.85]
C, V = "conductora", "pensionista"
GUION = {
    "name": "extra_trevino",
    "cover_text": ["DENTRO DE ÁLAVA", "PERO ES BURGOS", "EL CASO DE TREVIÑO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.4, 40.8, 2600], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(TRE, "TREVIÑO", 0.3)],
             "media": [sc("trozo", "El hueco del mapa")],
             "lines": [L("Este pueblo es de Burgos, pero para salir de él, tienes que pasar por Álava.", ["Burgos,", "salir", "Álava."])]},
    "stories": [
        story("que", "Treviño", [-3.4, 41, 3600], ["es"], [pin(TRE, "TREVIÑO")],
              [sc("trozo", "Rodeado de Álava", who=C, text="Rodeado por todas partes"), sc("lista", "Qué hay dentro", at("que2"), who=V, titulo="EL ENCLAVE", filas=[["Condado de Treviño", .4], ["La Puebla de Arganzón", 1.3]])],
              [L("Se llama Treviño, y es una isla. Pero sin mar: alrededor, todo es País Vasco.", ["Treviño,", "isla.", "sin", "Vasco."], card=title("Una isla sin mar", "Fuente: Wikipedia", "TREVIÑO")),
               L("Son dos municipios, y Vitoria la tienen al lado.", ["2", "municipios,", "Vitoria"], "Son 2 municipios, y Vitoria la tienen al lado.")]),
        story("por", "Treviño", [-3.4, 41, 3400], ["es"], [pin(TRE, "TREVIÑO"), pin(BUR, "BURGOS", .5)],
              [sc("pergamino", "Hace 800 años", titulo="TREVIÑO", sub="Para una familia noble de Castilla", flags=[], sellos=[{"text": "CASTILLA", "t": 1.6}]), sc("trozo", "Las provincias, 1833", at("por2"), text="1833: se queda igual")],
              [L("Viene de la Edad Media. El rey de Castilla se la dio a una familia de nobles, y quedó aparte de Álava.", ["Media.", "rey", "nobles,", "aparte"], card=title("El regalo de un rey", "Fuente: Wikipedia", "EDAD MEDIA")),
               L("En mil ochocientos treinta y tres dibujaron las provincias, y nadie lo cambió.", ["1833", "provincias,", "nadie"], "En 1833 dibujaron las provincias, y nadie lo cambió.")]),
        story("vid", "Treviño", [-3.4, 41, 3600], ["es"], [pin(TRE, "TREVIÑO")],
              [sc("lista", "Vivir entre dos sitios", who=V, titulo="VIVIR ALLÍ", filas=[["Médico: en Vitoria", .4], ["Colegio: en Vitoria", 1.2], ["Provincia: Burgos", 2]]), sc("trozo", "Burgos no lo suelta", at("vid2"), quien="BURGOS")],
              [L("Para muchas cosas, como el médico, van a Vitoria. Pero los papeles son de Burgos.", ["médico,", "Vitoria.", "papeles", "Burgos."], card=title("Médico en un lado, papeles en otro", "Fuente: Wikipedia", "HOY")),
               L("Han pedido varias veces pasarse a Álava. Y ahí siguen, en Burgos.", ["varias", "Álava.", "Burgos."])]),
        story("q", "Treviño", [-3.4, 40.8, 2600], ["es"], [pin(TRE, "TREVIÑO")],
              [sc("trozo", "¿Burgos o Álava?", quien="¿DE QUIÉN?")],
              [L("¿Tú lo cambiarías, o lo dejarías así? Te leo en comentarios.", ["cambiarías,", "así?", "comentarios."], card=title("¿Burgos o Álava?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Este pueblo es de Burgos, pero para salir de él tienes que pasar por Álava.\n\n• El enclave de Treviño está rodeado por completo de Álava, y tiene dos municipios: Condado de Treviño y La Puebla de Arganzón\n• Viene de la Edad Media: un rey de Castilla se lo dio a una familia noble\n• En 1833 se dibujaron las provincias y siguió siendo de Burgos\n• Han intentado pasar a Álava varias veces\n\n¿Lo cambiarías? 👇\n\nFuente: Wikipedia. Caricaturas y animaciones: G24.\n#treviño #burgos #alava #fronteras #g24",
}
