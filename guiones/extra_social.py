# «La mili de las mujeres con Franco»
# Fuentes (26-12-2026, por el buscador): El Español, Universidad de Murcia (Roda Alcantud), El Faro de Ceuta, Junta de Andalucía
#  Servicio Social, 1937-1978; solteras de 17 a 35; seis meses; exigido para pasaporte y carné de conducir; casadas exentas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
J = "joven_50"
GUION = {
    "name": "extra_social",
    "cover_text": ["ESPAÑA, HASTA 1978", "LA MILI", "DE LAS MUJERES"],
    "cover_cast": [{"who": J, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("docs63", "En la ventanilla", who=J, docs=["PASAPORTE", "CONDUCIR"])],
             "lines": [L("¿Mujer, soltera, y quieres carné de conducir? Con Franco, primero tenías que hacer esto.", ["soltera,", "conducir?", "Franco,", "esto."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("costura63", "Seis meses de esto", who=J), sc("lista", "¿A quién le tocaba?", at("que2"), who=J, titulo="SERVICIO SOCIAL", filas=[["Solteras", .3], ["De 17 a 35 años", 1.2], ["Unos seis meses", 2.4]])],
              [L("Se llamaba Servicio Social. Era como la mili, pero cosiendo, cocinando y ayudando gratis.", ["Servicio", "Social.", "mili,", "cosiendo,", "gratis."], card=title("El Servicio Social", "Fuente: Universidad de Murcia", "DE 1937 A 1978")),
               L("Era para solteras de diecisiete a treinta y cinco años. Y duraba unos seis meses.", ["solteras", "17", "35", "seis", "meses."], "Era para solteras de 17 a 35 años. Y duraba unos seis meses.")]),
        story("sin", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("docs63", "Sin servicio, nada", docs=["PASAPORTE", "CONDUCIR"], text="Sin servicio, no"), sc("docs63", "La otra salida", at("sin2"), who=J, gest="explica", docs=["BODA"], sello="LIBRE", ok=1)],
              [L("Si no lo hacías, no te daban ni el pasaporte ni el carné de conducir.", ["no", "pasaporte", "carné", "conducir."], card=title("Sin servicio, sin carné", "Fuente: El Español", "LO QUE PERDÍAS")),
               L("Solo te librabas con algún permiso especial. O casándote.", ["librabas", "permiso", "casándote."])]),
        story("fin", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("periodico", "1978", titulo="ADIÓS AL SERVICIO SOCIAL", tachar=0, sello="1978", sello_t=.8)],
              [L("Duró cuarenta años. Se acabó en mil novecientos setenta y ocho.", ["cuarenta", "años.", "1978."], "Duró 40 años. Se acabó en 1978.", card=title("Cuarenta años así", "Fuente: Universidad de Murcia", "1978"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("costura63", "¿A quién le tocó?", who=J, gest="saluda")],
              [L("Pregunta a tu madre o a tu abuela si lo hizo. Te leo en comentarios.", ["madre", "abuela", "comentarios."], card=title("¿Le tocó a tu abuela?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧵 ¿Mujer, soltera, y quieres carné de conducir? Con Franco, primero tenías que hacer esto.\n\n• El Servicio Social existió de 1937 a 1978. Era para mujeres solteras de 17 a 35 años\n• Duraba unos seis meses: clases de costura y cocina, y trabajo sin sueldo\n• Hacía falta para el pasaporte, el carné de conducir o algunos empleos\n• Las casadas quedaban libres, y también había exenciones por otros motivos\n\nPregunta a tu madre o a tu abuela 👇\n\nFuentes: Universidad de Murcia, El Español, El Faro de Ceuta. Caricaturas y animaciones: G24.\n#serviciosocial #mujeres #franquismo #historiadeespaña #g24",
}
