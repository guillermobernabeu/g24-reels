# «El helado más famoso del Tour»: Bahamontes, 1954
# Fuentes (26-12-2026, por el buscador): The Guardian (obituario, en inkl), El Debate, NOS, Biografías y Vidas, Cyclingnews
#  Col de Romeyère, 1954; dos radios rotos; esperaba al coche del equipo; mojó a los corredores con una botella y le multaron; ganó el Tour de 1959, primer español
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RO, PA, TO = [5.5, 45.1], [2.35, 48.86], [-4.02, 39.86]
B = "bahamontes"
GUION = {
    "name": "extra_bahamontes",
    "cover_text": ["TOUR DE 1954", "SE PARÓ A COMER", "UN HELADO"],
    "cover_cast": [{"who": B, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [2, 45, 2000], "drift": [0, 0, 1.12], "countries": ["fr"], "pins": [pin(RO, "ROMEYÈRE", 0.3)],
             "media": [sc("helado106", "En lo alto del puerto")],
             "lines": [L("Un español iba primero en el Tour y se paró a comerse un helado.", ["español", "primero", "Tour", "helado."])]},
    "stories": [
        story("que", "Francia", [2, 44, 2100], ["fr"], [pin(RO, "ROMEYÈRE")],
              [sc("helado106", "Esperando a los demás", text="Año 1954")],
              [L("Era Bahamontes, en mil novecientos cincuenta y cuatro. Subió un puerto el primero, se bajó de la bici y se pidió un helado.", ["Bahamontes,", "1954.", "primero,", "bici", "helado."], "Era Bahamontes, en 1954. Subió un puerto el primero, se bajó de la bici y se pidió un helado.", card=title("Federico Martín Bahamontes", "Fuente: El Debate", "TOUR DE FRANCIA DE 1954"))]),
        story("ver", "Francia", [2, 44, 2100], ["fr"], [pin(RO, "ROMEYÈRE")],
              [sc("lista", "La verdad", who=B, titulo="LA VERDAD", filas=[["No era chulería", .6], ["Rueda rota", 1.8], ["Sin coche", 3.2]])],
              [L("Todos pensaron que era chulería. Pero tenía dos radios rotos y estaba esperando al coche del equipo.", ["chulería.", "radios", "rotos", "coche"], card=title("Tenía la rueda rota", "Fuente: The Guardian", "NO ERA CHULERÍA"))]),
        story("fin", "París", [0, 44, 2000], ["fr", "es"], [pin(PA, "PARÍS"), pin(TO, "TOLEDO")],
              [sc("linea78", "Y llegó su día", hitos=[["1954", "El|helado", .3], ["1959", "Gana|el Tour", 1.2]], marca=1)],
              [L("Cinco años después ganó el Tour. Fue el primer español en hacerlo.", ["Cinco", "ganó", "Tour.", "primer", "español"], card=title("El primer español", "Fuente: Cyclingnews", "TOUR DE FRANCIA DE 1959"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(TO, "TOLEDO")],
              [sc("helado106", "El Águila de Toledo")],
              [L("¿De qué sabor te lo pedirías tú? Te leo en comentarios.", ["sabor", "comentarios."], card=title("¿De qué sabor?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍦 Un español iba primero en el Tour y se paró a comerse un helado.\n\n• Fue Federico Martín Bahamontes, en 1954, en lo alto del Col de Romeyère\n• No era chulería: tenía dos radios rotos y esperaba al coche de su equipo\n• En 1959 se convirtió en el primer español que ganó el Tour de Francia\n\n¿De qué sabor te lo pedirías? 👇\n\nFuentes: The Guardian, El Debate, Cyclingnews. Caricaturas y animaciones: G24.\n#bahamontes #tourdefrancia #ciclismo #historiadeespaña #g24",
}
