# «La escolta marroquí de Franco»: la Guardia Mora
# Fuentes (25-12-2026, por el buscador): Wikipedia (Guardia Mora), Ministerio de Defensa (Patrimonio Cultural), El Faro de Ceuta
#  creada en febrero de 1937; alojada en El Pardo; escolta de embajadores y jefes de Estado; Marruecos se independiza en 1956; las unidades marroquíes de escolta acaban en abril de 1958 (Defensa)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAR, TET = [-3.77, 40.52], [-5.37, 35.57]
F = "franco_1940"
GUION = {
    "name": "extra_guardiamora",
    "cover_text": ["MADRID, AÑOS 40", "LA ESCOLTA DE FRANCO", "ERA MARROQUÍ"],
    "cover_cast": [{"who": F, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-4.4, 38.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAR, "EL PARDO", 0.3)],
             "media": [sc("lanceros", "Palacio de El Pardo")],
             "lines": [L("A Franco lo escoltaban soldados marroquíes, a caballo, con capa y turbante.", ["Franco", "marroquíes,", "caballo,", "turbante."])]},
    "stories": [
        story("ori", "Marruecos", [-4.8, 36.2, 2900], ["es", "ma"], [pin(TET, "TETUÁN")],
              [sc("atril", "Francisco Franco", who=F), sc("lista", "Quiénes eran", at("ori2"), who=F, titulo="GUARDIA MORA", filas=[["Año 1937", .3], ["Soldados de Tetuán", 1.1], ["Escolta de Franco", 2]])],
              [L("Franco había hecho su carrera en África, y se fiaba de aquellas tropas.", ["carrera", "África,", "fiaba", "tropas."], card=title("Los hombres de África", "Fuente: Wikipedia", "FEBRERO 1937")),
               L("En plena guerra, formó con ellos su guardia personal.", ["guerra,", "guardia", "personal."])]),
        story("par", "El Pardo", [-4.4, 38.6, 3100], ["es"], [pin(PAR, "EL PARDO")],
              [sc("lanceros", "Con los embajadores", text="Desfiles y embajadores")],
              [L("Después de la guerra vivían en El Pardo, junto a su palacio. Y acompañaban a los embajadores por Madrid.", ["Pardo,", "palacio.", "embajadores", "Madrid."], card=title("De El Pardo a palacio", "Fuente: Wikipedia", "DESDE 1939"))]),
        story("fin", "Marruecos", [-4.8, 35.4, 2700], ["es", "ma"], [pin([-6.83, 34.02], "RABAT")],
              [sc("pergamino", "7 de abril de 1956", titulo="INDEPENDENCIA", sub="Marruecos, abril de 1956", flags=["ma", "es"], sellos=[{"text": "FIRMADO", "t": 1.6}]), sc("lanceros", "Los últimos", at("fin2"), n=1, text="1958")],
              [L("Pero en mil novecientos cincuenta y seis, Marruecos se hizo independiente.", ["1956,", "Marruecos", "independiente."], "Pero en 1956, Marruecos se hizo independiente.", card=title("Marruecos, independiente", "Fuente: Ministerio de Defensa", "1956")),
               L("Y no tenía sentido una escolta de otro país. Los últimos se fueron en mil novecientos cincuenta y ocho.", ["sentido", "otro", "país.", "1958."], "Y no tenía sentido una escolta de otro país. Los últimos se fueron en 1958.")]),
        story("q", "Madrid", [-4.4, 38.4, 2400], ["es"], [pin(PAR, "EL PARDO")],
              [sc("lanceros", "¿Lo sabías?")],
              [L("¿Sabías esto de Franco? Te leo en comentarios.", ["Sabías", "Franco?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐎 A Franco lo escoltaban soldados marroquíes, a caballo, con capa y turbante.\n\n• La Guardia Mora se formó en febrero de 1937, en plena guerra, con soldados de Tetuán\n• Después vivían en El Pardo y acompañaban a los embajadores por Madrid\n• En 1956 Marruecos se hizo independiente, y las últimas unidades desaparecieron en 1958\n\n¿Lo sabías? 👇\n\nFuentes: Ministerio de Defensa, Wikipedia, El Faro de Ceuta. Caricaturas y animaciones: G24.\n#franco #marruecos #historia #madrid #g24",
}
