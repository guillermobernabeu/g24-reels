# «El alquiler que Cuba no quiere cobrar»: Guantánamo
# Fuentes (25-12-2026, por el buscador): Star Tribune, Fox News, NZ Herald (Reuters, 2007), Now I Know
#  acuerdo de 1903, 2.000 $ en oro al año; tratado de 1934, 4.085 $ al año; el arriendo solo acaba si ambos lo aceptan; un único cheque cobrado, en 1959, por error según Castro; los demás, en un cajón
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GTM, HAB, WAS = [-75.13, 19.93], [-82.37, 23.11], [-77.04, 38.9]
F = "fidel_castro"
GUION = {
    "name": "extra_guantanamo",
    "cover_text": ["GUANTÁNAMO", "EL ALQUILER QUE CUBA", "NO QUIERE COBRAR"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-80, 28, 2200], "drift": [0, 0, 1.12], "countries": ["cu", "us"], "pins": [pin(GTM, "GUANTÁNAMO", 0.3)],
             "media": [sc("cheques", "Un cajón lleno de cheques")],
             "lines": [L("Estados Unidos paga un alquiler a Cuba cada año. Y Cuba no lo cobra.", ["Estados", "alquiler", "Cuba", "no"])]},
    "stories": [
        story("bas", "Guantánamo", [-80, 28, 2600], ["cu", "us"], [pin(GTM, "GUANTÁNAMO")],
              [sc("basegtmo", "La base de Guantánamo", text="Cuba | Estados Unidos"), sc("pergamino", "El contrato", at("bas2"), titulo="ALQUILER", sub="4.085 dólares al año, 1934", flags=["cu", "us"], sellos=[{"text": "SIN FECHA FINAL", "t": 1.8}])],
              [L("Es por la base de Guantánamo, que está en suelo cubano desde mil novecientos tres.", ["base", "Guantánamo,", "cubano", "1903."], "Es por la base de Guantánamo, que está en suelo cubano desde 1903.", card=title("Una base en Cuba", "Fuente: Star Tribune", "DESDE 1903")),
               L("El precio son unos cuatro mil dólares al año. Menos que un piso en Madrid.", ["4.000", "dólares", "año.", "piso"], "El precio son unos 4.000 dólares al año. Menos que un piso en Madrid.")]),
        story("fid", "La Habana", [-80, 27.5, 2400], ["cu", "us"], [pin(HAB, "LA HABANA"), pin(GTM, "GUANTÁNAMO")],
              [sc("atril", "Fidel Castro", who=F, fondo="liso"), sc("cheques", "Guardados en un cajón", at("fid2"), who=F, text="Sin cobrar")],
              [L("Cuando Fidel Castro llegó al poder, se cobró un cheque. Según él, por error.", ["Fidel", "Castro", "cheque.", "error."], card=title("Un cheque, por error", "Fuente: NZ Herald", "1959")),
               L("Los demás los guardó en un cajón. No quería el dinero. Quería la base.", ["demás", "cajón,", "dinero.", "base."])]),
        story("con", "Guantánamo", [-80, 28, 2500], ["cu", "us"], [pin(GTM, "GUANTÁNAMO")],
              [sc("basegtmo", "Los dos o ninguno", text="Solo acaba si los dos quieren")],
              [L("¿Y por qué no los echan? Porque el contrato solo termina si los dos países quieren.", ["echan?", "contrato", "dos", "quieren."], card=title("Solo si quieren los dos", "Fuente: Star Tribune", "TRATADO DE 1934"))]),
        story("q", "Cuba", [-80, 28, 2200], ["cu", "us"], [pin(GTM, "GUANTÁNAMO")],
              [sc("cheques", "¿Tú lo cobrarías?", text="4.085 dólares al año")],
              [L("¿Tú cobrarías el cheque? Te leo en comentarios.", ["cobrarías", "cheque?", "comentarios."], card=title("¿Tú lo cobrarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💵 Estados Unidos paga un alquiler a Cuba cada año. Y Cuba no lo cobra.\n\n• Es por la base de Guantánamo, en suelo cubano desde 1903\n• El precio quedó en 4.085 dólares al año en 1934\n• Tras la revolución se cobró un solo cheque, en 1959. Según Fidel Castro, por error. Los demás acabaron en un cajón\n• El contrato solo termina si los dos países están de acuerdo\n\n¿Tú lo cobrarías? 👇\n\nFuentes: Star Tribune, Fox News, NZ Herald. Caricaturas y animaciones: G24.\n#guantanamo #cuba #estadosunidos #historia #g24",
}
