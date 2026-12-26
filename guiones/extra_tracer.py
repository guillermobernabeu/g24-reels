# «Los seis hombres que iban a quedarse emparedados en Gibraltar»: Operación Tracer
# Fuentes (26-12-2026, por el buscador): Wikipedia (Operation Tracer), Forces News, Amusing Planet
#  6 voluntarios: un jefe, dos médicos, tres radiotelegrafistas; un año como mínimo y comida para siete; se canceló; la cueva se halló en los noventa (1996 o 1997 según la fuente); un médico lo confirmó y murió en 2010
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GI = [-5.35, 36.14]
M = "marino_uk"
GUION = {
    "name": "extra_tracer",
    "cover_text": ["GIBRALTAR", "SEIS HOMBRES", "ENCERRADOS EN LA ROCA"],
    "cover_cast": [{"who": M, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-4.5, 38, 2300], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GI, "GIBRALTAR", 0.3)],
             "media": [sc("roca101", "Dentro del Peñón", sella=True)],
             "lines": [L("Seis hombres aceptaron que los emparedaran vivos dentro del Peñón de Gibraltar.", ["Seis", "emparedaran", "vivos", "Gibraltar."])]},
    "stories": [
        story("que", "Gibraltar", [-4.5, 38, 2600], ["es"], [pin(GI, "GIBRALTAR")],
              [sc("duo", "El miedo de Londres", a="adolf_hitler", b="franco_1940", na="Hitler", nb="Franco")],
              [L("Era la Segunda Guerra Mundial. Los británicos temían que Hitler tomara Gibraltar, con ayuda de Franco.", ["Segunda", "Guerra", "Hitler", "Gibraltar,", "Franco."], card=title("Operación Tracer", "Fuente: Forces News", "SEGUNDA GUERRA MUNDIAL"))]),
        story("pla", "Gibraltar", [-4.5, 38, 2600], ["es"], [pin(GI, "GIBRALTAR")],
              [sc("rendija101", "Espiar por una rendija"), sc("lista", "El equipo", at("pla2"), who=M, titulo="SEIS HOMBRES", filas=[["Un jefe", .3], ["Dos médicos", .9], ["Tres de radio", 1.5], ["Comida: 7 años", 2.6]])],
              [L("El plan: quedarse dentro, mirar los barcos por una rendija y avisar por radio.", ["plan:", "rendija", "radio."], card=title("Espías dentro de la roca", "Fuente: Amusing Planet", "EL PLAN")),
               L("Había dos médicos, y comida para siete años.", ["médicos,", "comida", "siete", "años."])]),
        story("fin", "Gibraltar", [-4.5, 38, 2600], ["es"], [pin(GI, "GIBRALTAR")],
              [sc("roca101", "La cueva secreta", text="Hallada en los años 90")],
              [L("Los alemanes no llegaron, y nunca hizo falta. La cueva apareció por casualidad en los años noventa.", ["nunca", "cueva", "casualidad", "noventa."], "Los alemanes no llegaron, y nunca hizo falta. La cueva apareció por casualidad en los años 90.", card=title("Un golpe de aire", "Fuente: Amusing Planet", "CINCUENTA AÑOS DESPUÉS"))]),
        story("q", "Gibraltar", [-4.5, 38, 2300], ["es"], [pin(GI, "GIBRALTAR")],
              [sc("rendija101", "¿Lo harías?")],
              [L("¿Tú habrías entrado? Te leo en comentarios.", ["entrado?", "comentarios."], card=title("¿Tú habrías entrado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪨 Seis hombres aceptaron que los emparedaran vivos dentro del Peñón de Gibraltar.\n\n• La Operación Tracer se preparó por si el Eje tomaba Gibraltar en la Segunda Guerra Mundial\n• Eran un jefe, dos médicos y tres operadores de radio\n• Debían vigilar los barcos por unas rendijas y avisar a Londres. Tenían provisiones para siete años\n• Nunca hizo falta. Unos espeleólogos encontraron la cámara en los años noventa\n\n¿Tú habrías entrado? 👇\n\nFuentes: Forces News, Amusing Planet, Wikipedia. Caricaturas y animaciones: G24.\n#gibraltar #segundaguerramundial #espias #historia #g24",
}
