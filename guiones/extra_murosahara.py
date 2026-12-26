# «El muro de arena de 2.700 kilómetros»
# Fuentes (26-12-2026, por el buscador): Wikipedia, The National Interest, Público, Atlas Obscura
#  1980-1987; unos 2.700 km; millones de minas (cifras no verificables); separa la zona controlada por Marruecos de la del Frente Polisario
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SAH = [-11.5, 25.6]
S = "soldado_es"
GUION = {
    "name": "extra_murosahara",
    "cover_text": ["SÁHARA OCCIDENTAL", "UN MURO DE ARENA", "DE 2.700 KILÓMETROS"],
    "cover_cast": [{"who": "hassan_ii", "x": 540, "gest": "explica"}],
    "hook": {"cam": [-10, 28, 2600], "drift": [0, 0, 1.12], "countries": ["ma", "eh"], "pins": [pin(SAH, "EL MURO", 0.3)],
             "media": [sc("muro73", "En pleno desierto", largo=1)],
             "lines": [L("En medio del Sáhara hay un muro de arena de dos mil setecientos kilómetros.", ["Sáhara", "muro", "arena", "2.700"], "En medio del Sáhara hay un muro de arena de 2.700 kilómetros.")]},
    "stories": [
        story("que", "Sáhara Occidental", [-10, 27, 3000], ["ma", "eh"], [pin(SAH, "EL MURO")],
              [sc("atril", "Hassan II, rey de Marruecos", who="hassan_ii", fondo="ma"), sc("muro73", "1980 – 1987", at("que2"), text="Arena, piedra y garitas")],
              [L("España se fue del Sáhara, y Marruecos y los saharauis entraron en guerra.", ["España", "Sáhara,", "Marruecos", "saharauis", "guerra."], card=title("La guerra del Sáhara", "Fuente: Público", "DESDE 1975")),
               L("Marruecos lo fue levantando en los años ochenta, a trozos.", ["Marruecos", "ochenta,", "trozos."])]),
        story("min", "Sáhara Occidental", [-10, 27, 3000], ["ma", "eh"], [pin(SAH, "EL MURO")],
              [sc("muro73", "Peligro", text="Millones de minas")],
              [L("Tiene soldados, radares y millones de minas alrededor.", ["soldados,", "radares", "millones", "minas"], card=title("Rodeado de minas", "Fuente: The National Interest", "PELIGRO"))]),
        story("hoy", "Sáhara Occidental", [-10, 27, 3000], ["ma", "eh"], [pin(SAH, "EL MURO")],
              [sc("lista", "Hoy", who="archivero", titulo="EL SÁHARA", filas=[["Al oeste, Marruecos", .4], ["Al este, saharauis", 1.6]])],
              [L("Marruecos controla el lado del mar. Los saharauis, el del desierto.", ["Marruecos", "mar.", "saharauis,", "desierto."], card=title("Un país partido", "Fuente: Wikipedia", "HOY"))]),
        story("q", "Sáhara Occidental", [-10, 28, 2600], ["ma", "eh"], [pin(SAH, "EL MURO")],
              [sc("muro73", "¿Lo sabías?", largo=1)],
              [L("¿Habías oído hablar de este muro? Te leo en comentarios.", ["muro?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏜️ En el Sáhara hay un muro de arena de unos 2.700 kilómetros.\n\n• Marruecos lo levantó por tramos entre 1980 y 1987, durante la guerra con el Frente Polisario\n• Es de arena y piedra, con puestos militares y radares\n• Está rodeado de minas; se habla de millones, aunque nadie tiene la cifra exacta\n• Al oeste controla Marruecos; al este, el Polisario\n• Para la ONU, el Sáhara Occidental es un territorio pendiente de descolonizar\n\n¿Habías oído hablar de él? 👇\n\nFuentes: Público, The National Interest, Wikipedia. Caricaturas y animaciones: G24.\n#sahara #marruecos #fronteras #geopolitica #g24",
}
