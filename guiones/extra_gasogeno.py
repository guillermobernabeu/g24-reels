# «Los coches que iban con leña»: el gasógeno
# Fuentes (25-12-2026, por el buscador): Motor.es, El Debate, Universidad de La Rioja (Dialnet), Oficina Española de Patentes
#  de 179.500 vehículos antes de la guerra a unos 78.000; escasez de combustible; caldera de leña o carbón detrás del coche que da «gas pobre», con monóxido de carbono; invento de Georges Imbert, años 20; usado también en otros países en guerra
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
C, H = "conductora", "chulapo"
GUION = {
    "name": "extra_gasogeno",
    "cover_text": ["ESPAÑA, AÑOS 40", "COCHES", "QUE IBAN CON LEÑA"],
    "cover_cast": [{"who": H, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("gasogeno", "Un coche con caldera")],
             "lines": [L("Hubo un tiempo en que los coches en España llevaban una caldera detrás, y funcionaban con leña.", ["coches", "España", "caldera", "leña."])]},
    "stories": [
        story("por", "España", [-3, 39.8, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("nomina", "Los coches que quedaban", who=C, titulo="COCHES EN ESPAÑA", antes="En 1936", de=179500, a=78000, unit="", nota="Después de la guerra", bueno=False), sc("pergamino", "Sin gasolina", at("por2"), titulo="GASOLINA", sub="Racionada", flags=["es"], sellos=[{"text": "NO QUEDA", "t": 1.4}])],
              [L("Tras la Guerra Civil quedaban menos de la mitad de los coches.", ["Guerra", "Civil", "mitad", "coches."], card=title("Menos de la mitad", "Fuente: Motor.es", "AÑOS 40")),
               L("Y los que quedaban no tenían casi gasolina, con España aislada.", ["gasolina,", "aislada."], card=title("Un país sin gasolina", "Fuente: Motor.es", "AÑOS 40"))]),
        story("com", "España", [-3.7, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("gasogeno", "El gasógeno", who=H, parado=True), sc("lista", "Cómo arrancarlo", at("com2"), who=H, titulo="PARA ARRANCAR", filas=[["Meter leña", .4], ["Encenderla", 1.2], ["Esperar al gas", 2.0]])],
              [L("La solución se llamaba gasógeno: una caldera de leña o carbón, pegada al coche.", ["gasógeno:", "leña", "carbón,"], card=title("Se llamaba gasógeno", "Fuente: El Debate", "EL INVENTO")),
               L("Al quemarse con poco aire soltaba un gas, y ese gas movía el motor.", ["poco", "aire", "gas,", "motor."])]),
        story("pel", "España", [-3.7, 39.6, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "El peligro", titulo="CUIDADO CON EL GAS", sello="TÓXICO", sello_t=1.6, tachar=False), sc("gasogeno", "Un apaño de guerra", at("pel2"), text="También en Francia y Alemania")],
              [L("Era un apaño peligroso: ese gas era tóxico.", ["peligroso:", "tóxico."], card=title("Un gas muy tóxico", "Fuente: Universidad de La Rioja", "MONÓXIDO DE CARBONO")),
               L("Y no fue solo aquí. Con la guerra mundial también lo usaron franceses, británicos y alemanes.", ["franceses,", "británicos", "alemanes."], card=title("Media Europa iba con leña", "Fuente: El Debate", "GUERRA MUNDIAL"))]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("gasogeno", "El gasógeno")],
              [L("¿Alguien de tu familia llevó uno? Te leo en comentarios.", ["familia", "comentarios."], card=title("¿Alguien llevó uno?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪵 Hubo un tiempo en que los coches en España llevaban una caldera detrás, y funcionaban con leña.\n\n• Tras la Guerra Civil quedaban menos de la mitad de los coches, y casi no había gasolina\n• El gasógeno quemaba leña o carbón con poco aire, y el gas movía el motor\n• Era un apaño peligroso, porque ese gas es tóxico\n• En la guerra mundial también lo usaron franceses, británicos y alemanes\n\n¿Alguien de tu familia llevó uno? 👇\n\nFuentes: Motor.es, El Debate, Universidad de La Rioja. Animaciones: G24.\n#gasogeno #coches #posguerra #historiadeespaña #g24",
}
