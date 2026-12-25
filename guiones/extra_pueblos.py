# «Los 300 pueblos que construyó Franco»
# Fuentes (25-12-2026, por el buscador): Xataka, Wikipedia (Instituto Nacional de Colonización), Galaxia Gutenberg («Los pueblos de Franco», A. Cazorla)
#  ~300 pueblos en 27 provincias, 1940-1970, la mitad en Andalucía y Extremadura; casa y tierra a plazos; 5 años de tutela con parte de la cosecha; colonos de pueblos inundados por pantanos; Llanos del Caudillo, referéndum de 2004: 70 % por mantener el nombre
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, LLA = [-3.7, 40.42], [-3.32, 39.12]
F, C = "franco_mayor", "pescador"
GUION = {
    "name": "extra_pueblos",
    "cover_text": ["ESPAÑA, AÑOS 50", "300 PUEBLOS", "CONSTRUIDOS POR FRANCO"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": C, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-4.5, 38.6, 2500], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("pueblo", "Un pueblo nuevo", text="Unos 300 pueblos")],
             "lines": [L("Hay trescientos pueblos en España que no existían antes de Franco. Los construyó desde cero.", ["300", "pueblos", "Franco.", "cero."], "Hay 300 pueblos en España que no existían antes de Franco. Los construyó desde cero.")]},
    "stories": [
        story("don", "Andalucía y Extremadura", [-5, 37.8, 3100], ["es"], [pin([-5.98, 37.39], "ANDALUCÍA"), pin([-6.35, 39.0], "EXTREMADURA", 0.4)],
              [sc("pueblo", "Todos parecidos", cartel="PUEBLO NUEVO"), sc("presa", "Bajo el agua", at("don2"))],
              [L("La mitad están en Andalucía y Extremadura. Casas blancas, plaza e iglesia.", ["Andalucía", "Extremadura.", "iglesia."], card=title("La mitad, en el sur", "Fuentes: Xataka · Wikipedia", "1940 – 1970")),
               L("Algunos vecinos venían de pueblos que habían quedado debajo de un pantano.", ["vecinos", "debajo", "pantano."])],
              [who(F, at("don1", "Casas"), "Francisco Franco", "Dictador de España", "der", "explica", until=at("don2"))]),
        story("tra", "España", [-4.5, 38.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "El trato", who=C, titulo="LE DABAN", filas=[["Una casa", .5], ["Tierras", 1.2], ["Y una deuda", 2.4]]), sc("pueblo", "Cinco años de prueba", at("tra2"), who=C, cartel="BAJO TUTELA")],
              [L("A cada familia le daban casa y tierras, pero tenía que pagarlas durante años.", ["casa", "tierras,", "pagarlas", "años."], card=title("Casa y tierras, a plazos", "Fuentes: Xataka · Wikipedia", "LOS COLONOS")),
               L("Al principio le decían qué plantar y se quedaban con parte de la cosecha.", ["plantar", "parte", "cosecha."])]),
        story("nom", "Ciudad Real", [-3.5, 38.8, 3400], ["es"], [pin(LLA, "LLANOS DEL CAUDILLO")],
              [sc("pueblo", "Ciudad Real", cartel="LLANOS DEL CAUDILLO"), sc("periodico", "El referéndum", at("nom2"), titulo="EL PUEBLO VOTA", sello="70 % NO", sello_t=2.2, tachar=False)],
              [L("Varios llevaban su nombre, como Llanos del Caudillo.", ["nombre,", "Llanos", "Caudillo."], card=title("Con el nombre del dictador", "Fuente: Xataka", "2004")),
               L("En dos mil cuatro, los vecinos votaron si quitárselo. Siete de cada diez dijeron que no.", ["2004,", "votaron", "7", "10", "no."], "En 2004, los vecinos votaron si quitárselo. 7 de cada 10 dijeron que no.")]),
        story("q", "España", [-4.5, 38.6, 2500], ["es"], [pin(MAD, "MADRID")],
              [sc("pueblo", "Un pueblo nuevo", cartel="¿EL TUYO?")],
              [L("¿Tu pueblo es uno de ellos? Te leo en comentarios.", ["pueblo", "comentarios."], card=title("¿Tu pueblo es uno de ellos?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏘️ Hay unos 300 pueblos en España que no existían antes de Franco. Los construyó desde cero.\n\n• La mitad están en Andalucía y Extremadura\n• A cada familia le daban casa y tierras, pero tenía que pagarlas durante años\n• Algunos vecinos venían de pueblos que quedaron debajo de un pantano\n• En Llanos del Caudillo votaron en 2004 si cambiar el nombre: el 70 % dijo que no\n\n¿Tu pueblo es uno de ellos? 👇\n\nFuentes: Xataka, Wikipedia. Caricaturas y animaciones: G24.\n#pueblosdecolonizacion #franco #historiadeespaña #pueblos #g24",
}
