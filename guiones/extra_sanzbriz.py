# «El diplomático de Franco que salvó a miles de judíos»: Ángel Sanz Briz, Budapest, 1944
# Fuentes (25-12-2026, por el buscador): Yad Vashem, USHMM, Biblioteca del Congreso, Diario de Avisos
#  permiso inicial para 200 personas, que convirtió en 200 familias y fue ampliando; casas alquiladas con carteles de la legación; decreto de 1924 sobre sefardíes; entre 4.000 y 5.000 (USHMM), más de 5.200 según otras; Justo entre las Naciones. Tono serio; sin cifras animadas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BUD, MAD = [19.04, 47.5], [-3.7, 40.42]
S = "sanz_briz"
GUION = {
    "name": "extra_sanzbriz",
    "cover_text": ["BUDAPEST, 1944", "EL ESPAÑOL QUE", "SALVÓ A MILES"],
    "cover_cast": [{"who": S, "x": 540, "gest": "explica"}],
    "hook": {"cam": [17, 45.6, 2400], "drift": [0, 0, 1.12], "countries": ["hu"], "pins": [pin(BUD, "BUDAPEST", 0.3)],
             "media": [sc("cartas", "Budapest, 1944", who=S)],
             "lines": [L("Un diplomático español salvó a miles de judíos con un truco de papeles.", ["español", "salvó", "miles", "papeles."])]},
    "stories": [
        story("bud", "Hungría", [17, 45.6, 3000], ["hu"], [pin(BUD, "BUDAPEST")],
              [sc("protegida", "La legación de España", who=S), sc("atril", "Ángel Sanz Briz", at("bud2"), who=S)],
              [L("Se llamaba Ángel Sanz Briz. En mil novecientos cuarenta y cuatro llevaba la embajada en Budapest.", ["Sanz", "Briz.", "1944", "Budapest."], "Se llamaba Ángel Sanz Briz. En 1944 llevaba la embajada en Budapest.", card=title("Un joven diplomático", "Fuente: Yad Vashem", "VERANO DE 1944")),
               L("Los nazis estaban deportando a los judíos de Hungría.", ["nazis", "deportando", "Hungría."])]),
        story("tru", "Hungría", [17, 45.6, 3300], ["hu"], [pin(BUD, "BUDAPEST")],
              [sc("lista", "El truco", who=S, titulo="EL TRUCO", filas=[["200 personas", .4], ["No: 200 familias", 1.8], ["Y luego, más", 3.2]]), sc("cartas", "Más y más cartas", at("tru2"), who=S, text="Con sello de España")],
              [L("Consiguió permiso para proteger a doscientas personas. Y él lo cambió por doscientas familias.", ["200", "personas.", "200", "familias."], "Consiguió permiso para proteger a 200 personas. Y él lo cambió por 200 familias.", card=title("De personas a familias", "Fuente: Yad Vashem", "EL TRUCO")),
               L("Luego siguió haciendo cartas, una detrás de otra, sin pasarse nunca del número permitido. En apariencia.", ["cartas,", "número", "apariencia."])]),
        story("cas", "Hungría", [17, 45.6, 3100], ["hu"], [pin(BUD, "BUDAPEST")],
              [sc("protegida", "Casas con cartel español", who=S, text="Alquiladas por la legación")],
              [L("Alquiló edificios, les puso un cartel de España, y metió dentro a la gente.", ["edificios,", "cartel", "España,", "gente."], card=title("Casas con cartel español", "Fuente: USHMM", "BUDAPEST")),
               L("Se calcula que se salvaron unas cinco mil personas.", ["5.000", "personas."], "Se calcula que se salvaron unas 5.000 personas.", card=title("Unas 5.000 personas", "Fuentes: USHMM · Biblioteca del Congreso", "1944"))]),
        story("rec", "España", [6, 43.6, 1600], ["es", "hu"], [pin(BUD, "BUDAPEST"), pin(MAD, "MADRID", .4)],
              [sc("pergamino", "El reconocimiento", titulo="JUSTO ENTRE", sub="LAS NACIONES", flags=["es"], sellos=[{"text": "YAD VASHEM", "t": 1.4, "color": "verde"}])],
              [L("Israel lo nombró Justo entre las Naciones. Lo llaman el ángel de Budapest.", ["Justo", "Naciones.", "ángel", "Budapest."], card=title("El ángel de Budapest", "Fuente: Yad Vashem", "HOY"))]),
        story("q", "Hungría", [17, 45.6, 2400], ["hu"], [pin(BUD, "BUDAPEST")],
              [sc("protegida", "Ángel Sanz Briz", who=S)],
              [L("¿Te hablaron de él en el colegio? Te leo en comentarios.", ["colegio?", "comentarios."], card=title("¿Te hablaron de él?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕊️ Un diplomático español salvó a miles de judíos con un truco de papeles.\n\n• Ángel Sanz Briz llevaba la legación de España en Budapest en 1944\n• Le dejaron proteger a 200 personas: lo convirtió en 200 familias, y siguió ampliándolo\n• Alquiló edificios y les puso carteles de la legación española\n• El Museo del Holocausto de EE. UU. calcula entre 4.000 y 5.000 personas salvadas\n• Es Justo entre las Naciones\n\n¿Te hablaron de él en el colegio? 👇\n\nFuentes: Yad Vashem, USHMM, Biblioteca del Congreso. Caricaturas y animaciones: G24.\n#sanzbriz #budapest #holocausto #historia #g24",
}
