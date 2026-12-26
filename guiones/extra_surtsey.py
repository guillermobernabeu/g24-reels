# «La isla donde está prohibido entrar»: Surtsey, Islandia
# Fuentes (26-12-2026, por el buscador): Agencia de Medio Ambiente de Islandia, Atlas Obscura, Iceland Review (Ágúst Bjarnason), EarthSky
#  Nace el 14-11-1963; protegida en 1965; solo científicos con permiso, no se pueden llevar semillas; 1969: tomatera nacida de excrementos humanos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SU, RE = [-20.6, 63.3], [-21.9, 64.15]
GUION = {
    "name": "extra_surtsey",
    "cover_text": ["ISLANDIA, 1963", "LA ISLA PROHIBIDA", "QUE SALIÓ DEL MAR"],
    "hook": {"cam": [-17, 60, 1700], "drift": [0, 0, 1.12], "countries": ["is"], "pins": [pin(SU, "SURTSEY", 0.3)],
             "media": [sc("isla105", "14 de noviembre de 1963")],
             "lines": [L("Esta isla salió del mar en mil novecientos sesenta y tres. Y no te dejan pisarla.", ["isla", "mar", "1963.", "pisarla."], "Esta isla salió del mar en 1963. Y no te dejan pisarla.")]},
    "stories": [
        story("que", "Islandia", [-17, 60, 1800], ["is"], [pin(SU, "SURTSEY")],
              [sc("isla105", "La erupción", text="Una isla recién hecha")],
              [L("Se llama Surtsey. Un volcán la levantó al sur de Islandia, y los científicos vieron una oportunidad.", ["Surtsey.", "volcán", "Islandia,", "científicos"], card=title("Nació de un volcán", "Fuente: EarthSky", "SURTSEY, ISLANDIA"))]),
        story("nor", "Islandia", [-17, 60, 1800], ["is"], [pin(SU, "SURTSEY")],
              [sc("lista", "Para entrar", who="militar_dk", titulo="LAS NORMAS", filas=[["Solo científicos", .4], ["Con permiso", 1.2], ["Ni una semilla", 2.6]])],
              [L("Querían ver cómo llega la vida a un sitio vacío. Por eso nadie puede llevar ni una semilla.", ["vida", "vacío.", "semilla."], card=title("Un laboratorio natural", "Fuente: Agencia de Medio Ambiente", "PROTEGIDA DESDE 1965"))]),
        story("tom", "Islandia", [-17, 60, 1800], ["is"], [pin(SU, "SURTSEY")],
              [sc("isla105", "El misterio de 1969", planta=True, text="¿Y esto?")],
              [L("Y un día apareció una tomatera. El misterio duró poco: alguien había hecho caca en la isla.", ["tomatera.", "misterio", "caca", "isla."], card=title("Una planta sospechosa", "Fuente: Iceland Review", "AÑO 1969"))]),
        story("q", "Islandia", [-17, 60, 1700], ["is"], [pin(SU, "SURTSEY")],
              [sc("isla105", "Hoy sigue cerrada", planta=True)],
              [L("Hoy sigue cerrada. ¿Tú irías? Te leo en comentarios.", ["cerrada.", "irías?", "comentarios."], card=title("¿Tú irías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌋 Esta isla salió del mar en 1963. Y no te dejan pisarla.\n\n• Surtsey nació de una erupción submarina al sur de Islandia, que empezó el 14 de noviembre de 1963\n• Está protegida desde 1965: solo entran científicos con permiso, y no pueden llevar semillas\n• En 1969 apareció una tomatera. Había brotado de los excrementos de alguien que pasó por allí, según contó el botánico Ágúst Bjarnason 45 años después\n\n¿Tú irías? 👇\n\nFuentes: Agencia de Medio Ambiente de Islandia, Iceland Review, EarthSky. Animaciones: G24.\n#islandia #surtsey #volcan #curiosidades #g24",
}
