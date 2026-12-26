# «Franco borró el 1 de mayo del calendario»
# Fuentes (26-12-2026, por el buscador): Maldita.es, The Olive Press, Wikipedia (Labor Day in Spain)
#  suprimido en 1937; Fiesta de Exaltación del Trabajo el 18 de julio; Orden de 15-7-1947: gratificación de una semana de salario; Pío XII, San José Obrero, 1955; en España desde 1956; festivo laboral de nuevo en 1978
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F = "franco_1940"
GUION = {
    "name": "extra_mayo",
    "cover_text": ["ESPAÑA, 1937", "SE CARGÓ", "EL 1 DE MAYO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("hoja62", "España, 1937", dia="1", mes="MAYO", nota="FIESTA DEL TRABAJO", cambia=1.0, dia2="18", mes2="JULIO", nota2="FIESTA DEL TRABAJO")],
             "lines": [L("Franco borró el uno de mayo del calendario. Y puso su propia fiesta.", ["Franco", "1", "mayo", "propia", "fiesta."], "Franco borró el 1 de mayo del calendario. Y puso su propia fiesta.")]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("atril", "Otra fecha", who=F, fondo="es"), sc("hoja62", "El 18 de julio", at("que2"), dia="18", mes="JULIO", nota="DÍA DEL GOLPE DE 1936")],
              [L("El uno de mayo era la fiesta de los obreros. En plena guerra civil, la quitó.", ["1", "obreros.", "guerra", "quitó."], "El 1 de mayo era la fiesta de los obreros. En plena guerra civil, la quitó.", card=title("Adiós al 1 de mayo", "Fuente: The Olive Press", "1937")),
               L("La cambió al dieciocho de julio. Justo el día de su golpe de Estado.", ["18", "julio.", "golpe", "Estado."], "La cambió al 18 de julio. Justo el día de su golpe de Estado.")]),
        story("pag", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("lista", "La paga de julio", who=F, titulo="JULIO DE 1947", filas=[["Una semana de sueldo", .8], ["Para celebrarlo", 2.4]])],
              [L("Y en mil novecientos cuarenta y siete añadió una paga, para que lo celebraran. De ahí viene la extra de verano.", ["1947", "paga,", "celebraran.", "extra", "verano."], "Y en 1947 añadió una paga, para que lo celebraran. De ahí viene la extra de verano.", card=title("La paga del 18 de julio", "Fuente: Maldita.es", "1947"))]),
        story("igl", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("hoja62", "Vuelve, pero distinto", dia="1", mes="MAYO", nota="SAN JOSÉ OBRERO", text="Con misa, sin protestas"), sc("hoja62", "Y vuelve de verdad", at("igl2"), dia="1", mes="MAYO", nota="DÍA DEL TRABAJO", text="1978")],
              [L("En los cincuenta, el Papa convirtió el uno de mayo en San José Obrero. Y Franco lo aceptó, con misa.", ["Papa", "1", "José", "Obrero.", "misa."], "En los 50, el Papa convirtió el 1 de mayo en San José Obrero. Y Franco lo aceptó, con misa.", card=title("San José Obrero", "Fuente: Wikipedia", "1955 – 1956")),
               L("La fiesta de los trabajadores volvió con la democracia.", ["trabajadores", "volvió", "democracia."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("hoja62", "¿Lo sabías?", dia="18", mes="JULIO", nota="PAGA EXTRA")],
              [L("¿Sabías de dónde venía la paga? Te leo en comentarios.", ["dónde", "paga?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📅 Franco borró el 1 de mayo del calendario. Y puso su propia fiesta.\n\n• En 1937, en su zona, se suprimió el 1 de mayo. La fiesta del trabajo pasó al 18 de julio, el aniversario del golpe de 1936\n• En julio de 1947, una orden fijó una gratificación de una semana de sueldo para celebrarlo. Es el origen de la paga extra de verano\n• En 1955 el Papa declaró el 1 de mayo San José Obrero, y el régimen lo aceptó como fiesta religiosa\n• En 1978 volvió a ser el Día del Trabajo\n\n¿Lo sabías? 👇\n\nFuentes: Maldita.es, The Olive Press, Wikipedia. Caricaturas y animaciones: G24.\n#1demayo #pagaextra #franco #historiadeespaña #g24",
}
