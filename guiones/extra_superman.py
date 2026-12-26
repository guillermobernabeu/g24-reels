# «España prohibió a Superman»
# Fuentes (26-12-2026, por el buscador): CuCo, Cuadernos de Cómic (Univ. de Alcalá), eldiario.es, Dodmagazine
#  Veto de 1964 a la revista mexicana (Novaro) por sus poderes casi divinos; dura hasta 1970-1971; antes, en España lo habían llamado Ciclón
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
C = "censor"
GUION = {
    "name": "extra_superman",
    "cover_text": ["ESPAÑA, 1964", "SUPERMAN", "PROHIBIDO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("heroe93", "El enemigo más raro del régimen", veto=1.5)],
             "lines": [L("Franco prohibió a Superman. Tenía demasiados poderes.", ["Franco", "Superman.", "demasiados", "poderes."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("kiosco93", "Los quioscos de 1964", quita=1.6), at("que2", sc("lista", "Los motivos", who=C, titulo="EL CENSOR", filas=[["Vuela", .4], ["Lo puede todo", 1.1], ["Parece un dios", 2.2]]))],
              [L("En mil novecientos sesenta y cuatro desapareció de los quioscos.", ["1964", "desapareció", "quioscos."], "En 1964 desapareció de los quioscos.", card=title("Fuera de los quioscos", "Fuente: CuCo, Cuadernos de Cómic", "AÑO 1964")),
               L("A los censores les parecía casi un dios. Y eso, para la educación religiosa de los niños, era un problema.", ["censores", "dios.", "religiosa", "niños,"])]),
        story("nom", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("cine", "Su nombre español", titulo="CICLÓN", sub="Antes conocido como Superman")],
              [L("Y no era la primera vez que lo tocaban. Años antes le habían cambiado hasta el nombre. Aquí se llamaba Ciclón.", ["primera", "cambiado", "nombre.", "Ciclón."], card=title("Se llamaba Ciclón", "Fuente: CuCo, Cuadernos de Cómic", "EN LOS TEBEOS"))]),
        story("vue", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("heroe93", "La vuelta", text="Años setenta")],
              [L("No volvió a volar por España hasta los años setenta.", ["volar", "España", "setenta."], card=title("Volvió en los setenta", "Fuente: Dodmagazine", "EL REGRESO"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("kiosco93", "¿Y tú?")],
              [L("¿Qué tebeo leías tú de pequeño? Te leo en comentarios.", ["tebeo", "pequeño?", "comentarios."], card=title("¿Cuál era el tuyo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🦸 Franco prohibió a Superman. Tenía demasiados poderes.\n\n• En 1964 la censura vetó la revista de Superman que llegaba de México\n• El motivo: sus poderes casi divinos podían confundir la educación religiosa de los niños\n• Años antes, en los tebeos españoles, le habían cambiado el nombre: era «Ciclón»\n• No regresó hasta principios de los setenta\n\n¿Qué tebeo leías tú de pequeño? 👇\n\nFuentes: CuCo (Cuadernos de Cómic), eldiario.es, Dodmagazine. Caricaturas y animaciones: G24.\n#franco #censura #tebeos #historiadeespaña #g24",
}
