# «El país que vive de dos letras: .tv»
# Fuentes (26-12-2026, por el buscador): The World, Genbeta, Smithsonian, DFAT, Wikipedia
#  Tuvalu, unos 10.000 habitantes; le tocó el dominio .tv; contrato con GoDaddy desde 2021, unos 10 millones de dólares al año (estimación); 8,4 % de los ingresos públicos en 2019; punto más alto, unos 4,6 m; tratado con Australia, 280 visados al año
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TUV, CAN = [179.2, -8.52], [149.13, -35.28]
N, V = "nauruano", "camarera"
GUION = {
    "name": "extra_tuvalu",
    "cover_text": ["TUVALU, PACÍFICO", "RICOS POR 2 LETRAS", "EL PAÍS DEL .TV"],
    "cover_cast": [{"who": "conductora", "x": 540, "gest": "brazos"}],
    "hook": {"cam": [160, -16, 1300], "drift": [0, 0, 1.12], "countries": ["au", "nz", "tv"], "pins": [pin(TUV, "TUVALU", 0.3)],
             "media": [sc("atolon", "Tuvalu, Pacífico", monedas=1)],
             "lines": [L("Este país gana millones con dos letras. Y ni siquiera las eligió.", ["millones", "dos", "letras.", "eligió."])]},
    "stories": [
        story("let", "Tuvalu", [160, -16, 1450], ["au", "nz", "tv"], [pin(TUV, "TUVALU")],
              [sc("lista", "Cada país, sus letras", who="conductora", titulo="EN INTERNET", filas=[["España: .es", 0.4], ["Francia: .fr", 1.2], ["Tuvalu: .tv", 2.0]]), sc("atolon", "Punto te uve", at("let2"), text="Unos 10.000 habitantes")],
              [L("En internet, cada país tiene sus letras. España es punto es.", ["internet,", "país", "letras.", "España"], "En internet, cada país tiene sus letras. España es .es.", card=title("Cada país, sus letras", "Fuente: Genbeta", "DOMINIOS")),
               L("A Tuvalu, unas islas con diez mil personas, le tocó te uve. Como la tele.", ["Tuvalu,", "10.000", "te uve.", "tele."], "A Tuvalu, unas islas con 10.000 personas, le tocó .tv. Como la tele.")]),
        story("din", "Tuvalu", [160, -16, 1450], ["au", "nz", "tv"], [pin(TUV, "TUVALU")],
              [sc("atolon", "Llueven los dólares", monedas=1, text="Unos 10 millones al año")],
              [L("Y todas las webs de vídeos lo querían. Le pagan unos diez millones de dólares al año.", ["webs", "vídeos", "10", "millones", "dólares"], "Y todas las webs de vídeos lo querían. Le pagan unos 10 millones de dólares al año.", card=title("Diez millones al año", "Fuente: The World", "DESDE 2021"))]),
        story("mar", "Tuvalu", [160, -22, 1450], ["au", "nz", "tv"], [pin(TUV, "TUVALU"), pin(CAN, "CANBERRA", 0.4)],
              [sc("atolon", "El mar sube", ola=1, text="Punto más alto: 4,6 metros")],
              [L("El problema es que el mar sube, y las islas casi no levantan del agua.", ["problema", "mar", "sube,", "agua."], card=title("El mar sube", "Fuente: Smithsonian", "HOY")),
               L("Australia ya deja mudarse a doscientas ochenta personas cada año.", ["Australia", "mudarse", "280", "año."], "Australia ya deja mudarse a 280 personas cada año.")]),
        story("q", "Tuvalu", [160, -16, 1300], ["au", "nz", "tv"], [pin(TUV, "TUVALU")],
              [sc("atolon", "¿Lo sabías?")],
              [L("¿Conocías este país? Te leo en comentarios.", ["país?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📺 Este país gana millones con dos letras. Y ni siquiera las eligió.\n\n• A Tuvalu, unas islas del Pacífico con unos 10.000 habitantes, le tocó el dominio .tv\n• Se calcula que cobra unos 10 millones de dólares al año por alquilarlo\n• Su punto más alto está a unos 4,6 metros, y el mar sube\n• Desde un tratado con Australia, 280 personas pueden mudarse allí cada año\n\n¿Lo conocías? 👇\n\nFuentes: The World, Genbeta, Smithsonian, Gobierno de Australia. Caricaturas y animaciones: G24.\n#tuvalu #internet #geografia #curiosidades #g24",
}
