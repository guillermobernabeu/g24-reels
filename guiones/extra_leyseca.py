# «La isla francesa que se forró con la ley seca»
# Fuentes (26-12-2026, por el buscador): Smithsonian Magazine, CBC, Al Jazeera, spiritsselection.com
#  Saint-Pierre y Miquelon, a ~20 km de Terranova; almacén de alcohol hasta 1933; cajas usadas en casas; se dice que Al Capone se alojó en el Hotel Robert
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SPM = [-56.2, 46.8]
M, C = "marino_fr", "conductora"
GUION = {
    "name": "extra_leyseca",
    "cover_text": ["FRANCIA, JUNTO A CANADÁ", "LA ISLA QUE", "SE FORRÓ CON LA LEY SECA"],
    "cover_cast": [{"who": M, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-66, 45, 1000], "drift": [0, 0, 1.12], "countries": ["us"], "pins": [pin(SPM, "SAINT-PIERRE", 0.3)],
             "media": [sc("cajas67", "Saint-Pierre, años 20", casa=1)],
             "lines": [L("En esta isla hay casas hechas con cajas de whisky.", ["isla", "casas", "cajas", "whisky."])]},
    "stories": [
        story("que", "Saint-Pierre y Miquelon", [-66, 45, 1100], ["us", "ca"], [pin(SPM, "SAINT-PIERRE")],
              [sc("atril", "Francia, en América", who=M, fondo="fr")],
              [L("Es Saint-Pierre. Está pegada a Canadá, pero es Francia. De verdad: con euros y todo.", ["Saint-Pierre.", "Canadá,", "Francia.", "euros"], "Es Saint-Pierre. Está pegada a Canadá, pero es Francia. De verdad: con euros y todo.", card=title("Un trozo de Francia", "Fuente: Smithsonian", "JUNTO A CANADÁ"))]),
        story("ley", "Estados Unidos", [-76, 42, 900], ["us", "ca"], [pin(SPM, "SAINT-PIERRE")],
              [sc("cajas67", "El almacén", text="Whisky, ron, ginebra…"), sc("lista", "El negocio", at("ley2"), who=M, titulo="EL NEGOCIO", filas=[["Llega en barco", .3], ["Se guarda aquí", 1.2], ["Sale de noche", 2.1]])],
              [L("En los años veinte, Estados Unidos prohibió el alcohol. En la isla, no.", ["Estados", "Unidos", "prohibió", "alcohol.", "no."], card=title("La ley seca", "Fuente: Smithsonian", "1920 – 1933")),
               L("Así que se convirtió en el almacén de los contrabandistas.", ["almacén", "contrabandistas."])]),
        story("caj", "Saint-Pierre y Miquelon", [-66, 45, 1100], ["us", "ca"], [pin(SPM, "SAINT-PIERRE")],
              [sc("cajas67", "Sobraban cajas", casa=1, text="Paredes de madera de licor")],
              [L("Pasaban las botellas a sacos, y sobraban miles de cajas. Con esa madera arreglaban las casas.", ["botellas", "sacos,", "cajas.", "madera", "casas."], card=title("Casas de cajas", "Fuente: CBC", "NADA SE TIRA"))]),
        story("fin", "Saint-Pierre y Miquelon", [-66, 45, 1100], ["us", "ca"], [pin(SPM, "SAINT-PIERRE")],
              [sc("periodico", "1933", titulo="VUELVE EL ALCOHOL", tachar=0, sello="FIN DEL NEGOCIO", sello_t=.8)],
              [L("En mil novecientos treinta y tres se acabó la ley seca. Y la fiesta.", ["1933", "ley", "seca.", "fiesta."], "En 1933 se acabó la ley seca. Y la fiesta.", card=title("Se acabó la fiesta", "Fuente: CBC", "1933"))]),
        story("q", "Saint-Pierre y Miquelon", [-66, 45, 1000], ["us"], [pin(SPM, "SAINT-PIERRE")],
              [sc("cajas67", "¿Lo sabías?")],
              [L("¿Sabías que había Francia al lado de Canadá? Te leo en comentarios.", ["Francia", "Canadá?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🥃 En esta isla hay casas hechas con cajas de whisky.\n\n• Saint-Pierre y Miquelon está pegada a Canadá, pero es territorio francés y usa el euro\n• Durante la ley seca de Estados Unidos fue un gran almacén de alcohol para los contrabandistas\n• Las botellas se pasaban a sacos, y con la madera de miles de cajas se arreglaron casas\n• En 1933 acabó la prohibición, y también el negocio\n\n¿Lo sabías? 👇\n\nFuentes: Smithsonian Magazine, CBC. Caricaturas y animaciones: G24.\n#francia #canada #leyseca #islas #g24",
}
