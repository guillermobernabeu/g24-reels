# «El pueblo español al que se entra por Andorra»: Os de Civís (Lleida)
# Fuentes (25-12-2026, por el buscador): Escapada Rural, El Español, Idealista, Cronista, Wikipedia
#  municipio de Les Valls de Valira; carretera solo desde Sant Julià de Lòria; sin luz ni teléfono hasta los 80; 60 vecinos en 2022 (INE) y 117 en 2000; la leyenda de la pelea va como leyenda
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CIV = [1.44, 42.51]
C = "conductora"
GUION = {
    "name": "extra_civis",
    "cover_text": ["ES UN PUEBLO DE LLEIDA", "PERO SE ENTRA", "POR ANDORRA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [0.4, 40.6, 2900], "drift": [0, 0, 1.12], "countries": ["es", "ad"], "pins": [pin(CIV, "OS DE CIVÍS", 0.3)],
             "media": [sc("civis", "Os de Civís, Lleida")],
             "lines": [L("Este pueblo es español. Pero para llegar en coche, tienes que salir de España.", ["español.", "coche,", "salir", "España."])]},
    "stories": [
        story("car", "Os de Civís", [0.4, 40.6, 3700], ["es", "ad"], [pin(CIV, "OS DE CIVÍS")],
              [sc("civis", "Por el lado español", muro=True), sc("civis", "Por el lado de Andorra", at("car2"), text="La única carretera")],
              [L("Se llama Os de Civís, y está en los Pirineos. Por el lado español no hay carretera.", ["Os", "Civís,", "Pirineos.", "carretera."], card=title("Un pueblo sin entrada", "Fuente: Escapada Rural", "LLEIDA")),
               L("Así que entras en Andorra, subes por un valle, y vuelves a España.", ["Andorra,", "valle,", "vuelves", "España."])]),
        story("viv", "Os de Civís", [0.4, 40.6, 3300], ["es", "ad"], [pin(CIV, "OS DE CIVÍS")],
              [sc("lista", "La vida allí arriba", who=C, titulo="OS DE CIVÍS", filas=[["Luz: años 80", .5], ["Teléfono: años 80", 1.3], ["60 vecinos en 2022", 3.2]])],
              [L("La luz y el teléfono no llegaron hasta los años ochenta. Y hoy quedan unos sesenta vecinos.", ["luz", "teléfono", "80.", "60"], "La luz y el teléfono no llegaron hasta los años 80. Y hoy quedan unos 60 vecinos.", card=title("Sin luz hasta los 80", "Fuentes: Escapada Rural · INE", "60 VECINOS"))]),
        story("ley", "Pirineos", [0.4, 40.6, 3500], ["es", "ad"], [pin(CIV, "OS DE CIVÍS")],
              [sc("duo", "Cuenta la leyenda", a="burgues", b="chulapo", na="Un catalán", nb="Un andorrano")],
              [L("¿Y por qué es español? La leyenda dice que un catalán y un andorrano se pelearon por él, y ganó el catalán.", ["leyenda", "catalán", "andorrano", "ganó"], card=title("Una pelea por el pueblo", "Es una leyenda, no un hecho probado", "LA LEYENDA"))]),
        story("q", "Os de Civís", [0.4, 40.6, 2900], ["es", "ad"], [pin(CIV, "OS DE CIVÍS")],
              [sc("civis", "¿Vivirías aquí?")],
              [L("¿Vivirías en un sitio así? Te leo en comentarios.", ["Vivirías", "comentarios."], card=title("¿Vivirías aquí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛰️ Este pueblo es español. Pero para llegar en coche tienes que salir de España.\n\n• Os de Civís (Lleida) está en los Pirineos y su única carretera llega desde Andorra\n• La luz y el teléfono no llegaron hasta los años 80\n• En 2022 tenía 60 vecinos censados\n• La leyenda dice que un catalán y un andorrano se pelearon por él\n\n¿Vivirías en un sitio así? 👇\n\nFuentes: Escapada Rural, El Español, INE. Caricaturas y animaciones: G24.\n#pirineos #andorra #lleida #pueblos #g24",
}
