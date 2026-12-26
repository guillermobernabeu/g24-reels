# «El futbolista huido que le vino bien a Franco»
# Fuentes (26-12-2026, por el buscador): FC Barcelona, Wikipedia (László Kubala; Kubala, film), TheTVDB
#  salió de Hungría en 1949; sanción de la FIFA de un año; equipo Hungaria (enero de 1950); fichaje por el Barça el 15-6-1950; «Los ases buscan la paz» (estreno 1955), él hace de sí mismo; mensaje anticomunista
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BUD, BCN = [19.05, 47.5], [2.17, 41.39]
K, F = "ladislao_kubala", "franco_mayor"
GUION = {
    "name": "extra_kubala",
    "cover_text": ["BARCELONA, AÑOS 50", "HUYÓ DEL COMUNISMO", "Y LO HICIERON PELÍCULA"],
    "cover_cast": [{"who": K, "x": 300, "gest": "saluda"}, {"who": F, "x": 780, "gest": "quieto"}],
    "hook": {"cam": [8, 44, 1500], "drift": [0, 0, 1.12], "countries": ["es", "hu"], "pins": [pin(BUD, "BUDAPEST", 0.3), pin(BCN, "BARCELONA", 0.6)],
             "media": [sc("atril", "Ladislao Kubala", who=K, fondo="liso")],
             "lines": [L("Este futbolista huyó del comunismo. Y la España de Franco le hizo una película.", ["futbolista", "comunismo.", "Franco", "película."])]},
    "stories": [
        story("hui", "Hungría", [8, 44, 1600], ["es", "hu"], [pin(BUD, "BUDAPEST"), pin(BCN, "BARCELONA")],
              [sc("atril", "Una estrella húngara", who=K, fondo="hu"), sc("lista", "El castigo", at("hui2"), who=K, titulo="KUBALA", filas=[["Un año sin jugar", .4], ["Monta un equipo", 1.8], ["Todos, huidos", 2.9]])],
              [L("Era Kubala, una estrella de Hungría. En mil novecientos cuarenta y nueve se escapó de allí.", ["Kubala,", "Hungría.", "1949", "escapó"], "Era Kubala, una estrella de Hungría. En 1949 se escapó de allí.", card=title("La fuga de Kubala", "Fuente: FC Barcelona", "1949")),
               L("Lo castigaron un año sin jugar. Así que montó un equipo de refugiados, y llegaron a España.", ["castigaron", "equipo", "refugiados,", "España."])]),
        story("bar", "España", [-1, 40.5, 2800], ["es"], [pin(BCN, "BARCELONA")],
              [sc("palco", "El Barça lo ficha", who=K, text="15 de junio de 1950")],
              [L("Lo querían el Madrid y el Barça. Ganó el Barça, y el Gobierno ayudó con los papeles.", ["Madrid", "Barça.", "Gobierno", "papeles."], card=title("Lo querían los dos", "Fuente: Wikipedia", "JUNIO DE 1950"))]),
        story("pel", "España", [-1, 40.5, 2800], ["es"], [pin(BCN, "BARCELONA")],
              [sc("cine", "La película, 1955", titulo="LOS ASES BUSCAN LA PAZ", sub="Kubala hace de Kubala"), sc("duo", "Una historia perfecta", at("pel2"), a=K, b=F, na="Kubala", nb="Franco")],
              [L("En mil novecientos cincuenta y cinco se estrenó la película de su fuga. Y Kubala hacía de Kubala.", ["1955", "película", "fuga.", "Kubala."], "En 1955 se estrenó la película de su fuga. Y Kubala hacía de Kubala.", card=title("Kubala hace de Kubala", "Fuente: Wikipedia", "CINE, 1955")),
               L("Para Franco era perfecta: el bueno escapaba de los comunistas.", ["Franco", "perfecta:", "bueno", "comunistas."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(BCN, "BARCELONA")],
              [sc("atril", "¿Lo viste jugar?", who=K, fondo="liso")],
              [L("¿Alguien de tu casa lo vio jugar? Te leo en comentarios.", ["casa", "jugar?", "comentarios."], card=title("¿Lo vieron en tu casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ Este futbolista huyó del comunismo. Y la España de Franco le hizo una película.\n\n• Ladislao Kubala se escapó de Hungría en 1949. Le castigaron un año sin jugar\n• Montó un equipo de refugiados, el Hungaria, que jugó partidos en España\n• En junio de 1950 lo fichó el Barça, con ayuda de contactos en el Gobierno\n• En 1955 se estrenó «Los ases buscan la paz», sobre su fuga. Hacía de sí mismo, y el mensaje contra el comunismo encajaba con el régimen\n\n¿Alguien de tu casa lo vio jugar? 👇\n\nFuentes: FC Barcelona, Wikipedia. Caricaturas y animaciones: G24.\n#kubala #barça #futbol #historiadeespaña #g24",
}
