# «El oro que España mandó a Moscú»
# Fuentes (25-12-2026, por el buscador): Fundación Juan March (archivo Linz), El Faro de Ceuta, Wikipedia (Moscow Gold), Á. Viñas «Oro, guerra, diplomacia»
#  510 t, 72,6 % de la reserva; Cartagena 22/25-10-1936 → Odesa 2/9-11; 193 t a Francia; se gastó en armas y suministros; el oro se agotó en 1938; la dictadura lo llamó robo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

CAR, ODE, MOS = [-0.98, 37.6], [30.73, 46.48], [37.62, 55.75]
GUION = {
    "name": "extra_oro",
    "cover_text": ["GUERRA CIVIL, 1936", "510 TONELADAS", "EL ORO DE MOSCÚ"],
    "cover_cast": [{"who": "juan_negrin", "x": 310, "gest": "explica"}, {"who": "iosif_stalin", "x": 770, "gest": "duda"}],
    "hook": {"cam": [16, 44, 1150], "drift": [0, 0, 1.2], "countries": ["es", "sq"], "pins": [pin(CAR, "CARTAGENA", 0.4), pin(MOS, "MOSCÚ", 0.9)],
             "media": [sc("oro", "El oro del Banco de España", n=510)],
             "lines": [L("España mandó a Moscú quinientas diez toneladas de oro. Y nunca volvieron.", ["Moscú", "510", "nunca"], "España mandó a Moscú 510 toneladas de oro. Y nunca volvieron.")]},
    "stories": [
        story("gue", "Madrid", [-3.0, 39.6, 2600], ["es"], [pin([-3.7, 40.42], "MADRID"), pin(CAR, "CARTAGENA", at("gue2"))],
              [sc("periodico", "España, 1936", titulo="GUERRA CIVIL", sello="1936", tachar=False, sello_t=1.0), sc("oro", "Juan Negrín", at("gue1", "ministro"), who="juan_negrin"), sc("oro", "Más del 70 % de la reserva", at("gue2"), n=510, text="Más del 70 %")],
              [L("Era mil novecientos treinta y seis, en plena Guerra Civil. El ministro de Hacienda, Juan Negrín, sacó el oro de Madrid.", ["1936,", "Negrín,", "oro"],
                 "Era 1936, en plena Guerra Civil. El ministro de Hacienda, Juan Negrín, sacó el oro de Madrid.", title("El oro sale de Madrid", "Fuentes: Fundación March · Viñas", "1936")),
               L("Era más del setenta por ciento de la reserva del Banco de España.", ["70", "reserva"], "Era más del 70 % de la reserva del Banco de España.")],
              [who("juan_negrin", at("gue1", "Juan"), "Juan Negrín", "Ministro de Hacienda", "der", "explica")]),
        story("bar", "Cartagena – Odesa", [15, 41, 1250], ["es", "sq"], [pin(CAR, "CARTAGENA"), pin(ODE, "ODESA", at("bar1", "Odesa"))],
              [sc("barcos", "Rumbo a Odesa", flag="su")],
              [L("En octubre, cuatro barcos soviéticos lo cargaron en Cartagena y lo llevaron a Odesa. De ahí, a Moscú.", ["4", "Cartagena", "Odesa.", "Moscú."],
                 "En octubre, 4 barcos soviéticos lo cargaron en Cartagena y lo llevaron a Odesa. De ahí, a Moscú.", title("Cuatro barcos cargados de oro", "Fuentes: Fundación March · El Faro de Ceuta", "OCT 1936"))],
              arcs=[{"from": CAR, "to": ODE, "at": 1.2, "dur": 2.4}, {"from": ODE, "to": MOS, "at": 4.6, "dur": 1.2}]),
        story("arm", "Moscú", [34, 53, 1700], ["sq"], [pin(MOS, "MOSCÚ")],
              [sc("atril", "Iósif Stalin", who="iosif_stalin", fondo="su"), sc("oro", "El oro se acaba", at("arm2"), n=510, vacio=True, who="iosif_stalin")],
              [L("A cambio, Stalin vendió a la República aviones, tanques y armas.", ["Stalin", "aviones,", "armas."], card=title("Oro a cambio de armas", "Fuente: Á. Viñas", "1936 – 1938")),
               L("Y en el verano de mil novecientos treinta y ocho ya no quedaba nada.", ["1938", "nada."], "Y en el verano de 1938 ya no quedaba nada.")],
              [who("iosif_stalin", at("arm1", "Stalin"), "Iósif Stalin", "Líder de la Unión Soviética", "izq", "explica")]),
        story("pol", "España", [-3.7, 40.0, 2500], ["es"], [],
              [sc("periodico", "Propaganda de la dictadura", titulo="EL ORO DE MOSCÚ", sello="PROPAGANDA", tachar=False, sello_t=1.6), sc("duo", "Dos versiones", at("pol2"), a="franco_mayor", b="juan_negrin", na="Robo", nb="Compra", fondo="congreso")],
              [L("Franco lo usó durante décadas. Decía que era un robo.", ["Franco", "robo."], card=title("¿Robo o compra de armas?", "Fuentes: Á. Viñas · Fundación March")),
               L("Los papeles que estudió el historiador Ángel Viñas dicen otra cosa: se gastó en la guerra.", ["Viñas", "gastó", "guerra."])],
              [who("franco_mayor", at("pol1", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica", at("pol2"))]),
        story("q", "España", [16, 44, 1200], ["es", "sq"], [pin(CAR, "CARTAGENA"), pin(MOS, "MOSCÚ")],
              [sc("oro", "El oro de Moscú", n=510)],
              [L("¿Habías oído hablar del oro de Moscú? Te leo en comentarios.", ["oro", "Moscú?", "comentarios."], card=title("¿Conocías esta historia?", "G24"))], drift=(0, 0, .94)),
    ],
    "post": "🪙 En 1936, España mandó a Moscú 510 toneladas de oro. Y nunca volvieron.\n\n• Era más del 70 % de la reserva del Banco de España\n• Salió de Cartagena en cuatro barcos soviéticos\n• Se gastó en aviones, tanques y armas para la República\n• La dictadura lo presentó como un robo; los archivos cuentan que se gastó en la guerra\n\n¿Conocías esta historia? 👇\n\nFuentes: Ángel Viñas, Fundación Juan March, El Faro de Ceuta. Caricaturas y animaciones: G24.\n#orodemoscu #guerracivil #historia #españa #g24",
}
