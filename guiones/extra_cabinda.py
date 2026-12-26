# «El trozo de Angola que no toca Angola»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Cabinda Province, Republic of Cabinda, Treaty of Simulambuco), Conciliation Resources
#  exclave de Angola; Conferencia de Berlín, 1885: el Estado Libre del Congo llega a la desembocadura del río; grandes campos de petróleo en el mar; conflicto separatista abierto
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAB, LUA = [12.2, -5.55], [13.25, -8.84]
C = "conductora"
GUION = {
    "name": "extra_cabinda",
    "cover_text": ["ÁFRICA", "ANGOLA TIENE", "UN TROZO SUELTO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [18, -8, 900], "drift": [0, 0, 1.15], "countries": ["ao"], "pins": [pin(CAB, "CABINDA", 0.3)],
             "media": [sc("cabinda", "Cabinda")],
             "lines": [L("Este trozo de África es Angola. Pero no toca Angola.", ["trozo", "África", "Angola."])]},
    "stories": [
        story("que", "Angola", [18, -8, 1000], ["ao", "cd"], [pin(CAB, "CABINDA"), pin(LUA, "LUANDA", 0.5)],
              [sc("cabinda", "El Congo, en medio", franja=1.6)],
              [L("Se llama Cabinda. Y lo que hay en medio es otro país, la República Democrática del Congo.", ["Cabinda.", "medio", "otro", "país,", "Congo."], card=title("Otro país en medio", "Fuente: Wikipedia", "CABINDA"))]),
        story("ber", "Angola", [18, -8, 1000], ["ao", "cd"], [pin(CAB, "CABINDA")],
              [sc("pergamino", "El reparto de África", titulo="BERLÍN, 1885", sub="Europa se reparte África", flags=["be", "pt"], sello="REPARTIDO", sello_t=1.8), sc("cabinda", "La salida al mar", at("ber2"), franja=.8)],
              [L("En mil ochocientos ochenta y cinco, Europa se repartía África en una mesa de Berlín.", ["1885,", "Europa", "repartía", "África", "Berlín."], "En 1885, Europa se repartía África en una mesa de Berlín.", card=title("Un reparto en Berlín", "Fuente: Wikipedia", "1885")),
               L("Al Congo le dieron una salida al mar. Y Cabinda se quedó al otro lado.", ["Congo", "salida", "mar.", "Cabinda", "lado."])]),
        story("pet", "Angola", [18, -8, 1000], ["ao", "cd"], [pin(CAB, "CABINDA")],
              [sc("cabinda", "Petróleo en el mar", petroleo=1)],
              [L("Es pequeña, pero frente a su costa hay muchísimo petróleo. Por eso nadie quiere soltarla.", ["pequeña,", "costa", "muchísimo", "petróleo.", "soltarla."], card=title("Pequeña y con petróleo", "Fuente: Wikipedia", "FRENTE A LA COSTA"))]),
        story("sep", "Angola", [18, -8, 1000], ["ao", "cd"], [pin(CAB, "CABINDA")],
              [sc("cabinda", "¿Un país aparte?", sola=1)],
              [L("Allí hay grupos que piden ser un país aparte. Es un conflicto que sigue abierto.", ["país", "aparte.", "conflicto", "abierto."], card=title("Un conflicto abierto", "Fuente: Conciliation Resources", "DESDE HACE DÉCADAS"))]),
        story("q", "Angola", [18, -8, 900], ["ao"], [pin(CAB, "CABINDA")],
              [sc("cabinda", "¿Lo sabías?")],
              [L("¿Te habías fijado en el mapa? Te leo en comentarios.", ["fijado", "mapa?", "comentarios."], card=title("¿Te habías fijado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Este trozo de África es Angola. Pero no toca Angola.\n\n• Se llama Cabinda, y en medio está la República Democrática del Congo\n• Viene del reparto de África de 1885: al Congo le dieron una salida al mar por la desembocadura del río\n• Frente a su costa hay grandes campos de petróleo\n• Hay grupos que piden la independencia, y el conflicto sigue abierto\n\n¿Te habías fijado? 👇\n\nFuentes: Wikipedia, Conciliation Resources. Animaciones: G24.\n#angola #africa #fronteras #mapas #g24",
}
