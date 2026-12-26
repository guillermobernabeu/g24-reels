# «La frase más famosa del cine no se oía en España»: Lo que el viento se llevó, 1950
# Fuentes (26-12-2026, por el buscador): M. Ortega Sáez, Hermēneus 26 (Universidad de Valladolid), Universitat de Barcelona, Espinof
#  EE. UU. 1939; España 1950; la censura rechazó la traducción literal; «me importa un bledo» se popularizó después, no está en el doblaje autorizado
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
G = "clark_gable"
GUION = {
    "name": "extra_viento",
    "cover_text": ["CINE, 1950", "LA FRASE MÁS FAMOSA", "QUE NADIE DIJO"],
    "cover_cast": [{"who": G, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("cine", "La película", titulo="LO QUE EL VIENTO", sub="SE LLEVÓ")],
             "lines": [L("La frase más famosa del cine no salía en la película. Al menos, en España.", ["frase", "famosa", "no", "película.", "España."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("atril", "Rhett Butler", who=G, fondo="liso")],
              [L("Francamente, querida, me importa un bledo. Seguro que la has oído.", ["Francamente,", "querida,", "bledo."], card=title("«Me importa un bledo»", "Fuente: Espinof", "LO QUE EL VIENTO SE LLEVÓ"))]),
        story("cen", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("atril", "La censura", who="censor", fondo="liso"), sc("periodico", "Once años después", at("cen2"), titulo="¡POR FIN, EN CINES!", tachar=0, sello="1950", sello_t=.8)],
              [L("Pues la censura de Franco no la dejó pasar así, y la suavizaron.", ["censura", "Franco", "suavizaron."], card=title("Una frase suavizada", "Fuente: Universidad de Valladolid", "LA CENSURA")),
               L("Aquí se estrenó en mil novecientos cincuenta. Once años tarde.", ["1950.", "Once", "años"], "Aquí se estrenó en 1950. Once años tarde.")]),
        story("fin", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("cine", "En la sala", titulo="FIN", sub="1950", text="Más de un millón de espectadores")],
              [L("La vio más de un millón de personas. Y la frase del bledo se hizo famosa después.", ["millón", "bledo", "famosa", "después."], card=title("Un exitazo", "Fuente: Espinof", "AÑO 1950"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("cine", "¿Tu frase favorita?", titulo="¿Y LA TUYA?")],
              [L("¿Cuál es tu frase de cine favorita? Te leo en comentarios.", ["frase", "favorita?", "comentarios."], card=title("¿Y la tuya?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 La frase más famosa del cine no salía en la película. Al menos, en España.\n\n• «Lo que el viento se llevó» se estrenó en Estados Unidos en 1939 y en España en 1950\n• La censura rechazó la traducción literal de la frase final de Rhett Butler, y el doblaje la suavizó\n• «Me importa un bledo» se hizo popular más tarde: no formaba parte del doblaje autorizado\n• Aun así, fue un éxito, con más de un millón de espectadores\n\n¿Cuál es tu frase de cine favorita? 👇\n\nFuentes: revista Hermēneus (Universidad de Valladolid), Espinof. Caricaturas y animaciones: G24.\n#cine #loqueelvientosellevo #censura #franco #g24",
}
