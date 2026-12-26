# «El pueblo de Alaska que vive en Canadá»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Atlas Obscura, Yahoo News, The Alaska Life
#  Hyder: 48 vecinos (censo de 2020); por carretera solo desde Stewart (Canadá); sin control al entrar, aduana canadiense al volver; prefijo telefónico canadiense; hora de la Columbia Británica
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HYD = [-130.03, 55.92]
P = "granjero_au"
GUION = {
    "name": "extra_hyder",
    "cover_text": ["HYDER, ALASKA", "EL PUEBLO AMERICANO", "QUE VIVE EN CANADÁ"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-122, 52, 1000], "drift": [0, 0, 1.12], "countries": ["us", "ca"], "pins": [pin(HYD, "HYDER", 0.3)],
             "media": [sc("hyder83", "Una calle, dos países")],
             "lines": [L("Este pueblo es de Estados Unidos. Pero para llegar en coche tienes que pasar por Canadá.", ["Estados", "Unidos.", "coche", "Canadá."])]},
    "stories": [
        story("que", "Estados Unidos", [-122, 52, 1200], ["us", "ca"], [pin(HYD, "HYDER")],
              [sc("hyder83", "Hyder", text="48 vecinos")],
              [L("Se llama Hyder, y está en la punta de Alaska. Son cuarenta y ocho vecinos.", ["Hyder,", "Alaska.", "48", "vecinos."], "Se llama Hyder, y está en la punta de Alaska. Son 48 vecinos.", card=title("Cuarenta y ocho vecinos", "Fuente: Wikipedia", "CENSO DE 2020"))]),
        story("rar", "Canadá", [-122, 52, 1200], ["us", "ca"], [pin(HYD, "HYDER")],
              [sc("lista", "Más canadienses que nadie", who=P, titulo="DE CANADÁ", filas=[["El teléfono", .3], ["La hora", 1.0], ["La única carretera", 1.7]])],
              [L("La única carretera va a Canadá. Usan el teléfono de Canadá, y hasta la hora de Canadá.", ["carretera", "teléfono", "hora", "Canadá."], card=title("Casi canadienses", "Fuentes: Wikipedia · Atlas Obscura", "DÍA A DÍA"))]),
        story("adu", "Canadá", [-122, 52, 1200], ["us", "ca"], [pin(HYD, "HYDER")],
              [sc("hyder83", "Entrar, sin control", text="La aduana, solo al salir")],
              [L("Y lo mejor: al entrar no hay ni un policía. Pero para salir, sí te piden los papeles. Los canadienses.", ["entrar", "policía.", "salir,", "papeles.", "canadienses."], card=title("Entras gratis, sales con papeles", "Fuente: Atlas Obscura", "LA ADUANA"))]),
        story("q", "Estados Unidos", [-122, 52, 1000], ["us", "ca"], [pin(HYD, "HYDER")],
              [sc("hyder83", "¿Te irías a vivir?")],
              [L("¿Vivirías en un sitio así? Te leo en comentarios.", ["Vivirías", "así?", "comentarios."], card=title("¿Vivirías allí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Este pueblo es de Estados Unidos. Pero para llegar en coche tienes que pasar por Canadá.\n\n• Se llama Hyder, está en Alaska y tenía 48 vecinos en el censo de 2020\n• Su única carretera lleva a Stewart, en Canadá\n• Usan prefijo de teléfono canadiense y la hora del lado canadiense\n• Al entrar no hay control de fronteras, pero al volver pasas la aduana de Canadá\n\n¿Vivirías en un sitio así? 👇\n\nFuentes: Atlas Obscura, Yahoo News, Wikipedia. Caricaturas y animaciones: G24.\n#alaska #canada #fronteras #curiosidades #g24",
}
