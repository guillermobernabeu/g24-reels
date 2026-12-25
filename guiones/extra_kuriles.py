# «Rusia y Japón siguen sin firmar la paz»: las Kuriles
# Fuentes (25-12-2026, por el buscador): Wikipedia, nippon.com, Fundación Sasakawa, Meduza (8-4-2025)
#  declaración conjunta de 1956: fin del estado de guerra, sin tratado de paz; Habomai y Shikotan tras el tratado; 2018 Abe y Putin acuerdan acelerar
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KUR, TOK, MOS = [146.5, 44.4], [139.69, 35.68], [37.62, 55.75]
PUT, ABE = "vladimir_putin", "shinzo_abe"
GUION = {
    "name": "extra_kuriles",
    "cover_text": ["RUSIA Y JAPÓN", "SIN PAZ", "DESDE 1945"],
    "cover_cast": [{"who": PUT, "x": 310, "gest": "duda"}, {"who": ABE, "x": 770, "gest": "explica"}],
    "hook": {"cam": [142, 42, 2300], "drift": [0, 0, 1.12], "countries": ["jp", "ru"], "pins": [pin(KUR, "ISLAS KURILES", 0.4)],
             "media": [sc("kuriles", "Las cuatro islas")],
             "lines": [L("Rusia y Japón todavía no han firmado la paz de la Segunda Guerra Mundial. Por cuatro islas.", ["Rusia", "Japón", "paz", "4", "islas."], "Rusia y Japón todavía no han firmado la paz de la Segunda Guerra Mundial. Por 4 islas.")]},
    "stories": [
        story("ini", "Islas Kuriles", [145, 43.5, 4300], ["jp", "ru"], [pin(KUR, "ISLAS KURILES")],
              [sc("barcos", "La llegada soviética", flag="su"), sc("kuriles", "Las cuatro islas", at("ini2"), text="Al norte de Japón")],
              [L("En mil novecientos cuarenta y cinco, con Japón ya derrotado, la Unión Soviética ocupó estas islas.", ["1945,", "Japón", "Soviética", "islas."], "En 1945, con Japón ya derrotado, la Unión Soviética ocupó estas islas.", title("La Unión Soviética toma las islas", "Fuentes: nippon.com · Wikipedia", "1945")),
               L("Japón dice que son suyas. Rusia, que las ganó en la guerra.", ["Japón", "suyas.", "Rusia,", "ganó"])]),
        story("ofe", "Islas Kuriles", [146, 44, 4700], ["jp", "ru"], [pin(KUR, "ISLAS KURILES")],
              [sc("kuriles", "La oferta", dos=True, text="Oferta de 1956"), sc("pergamino", "La paz pendiente", at("ofe2"), titulo="TRATADO DE PAZ", sub="Rusia y Japón", flags=["ru", "jp"], sellos=[{"text": "SIN FIRMAR", "t": 1.6}])],
              [L("En mil novecientos cincuenta y seis, Moscú ofreció devolver las dos más pequeñas. Japón quería las cuatro.", ["1956,", "2", "pequeñas.", "Japón", "4."], "En 1956, Moscú ofreció devolver las 2 más pequeñas. Japón quería las 4.", title("Dos islas o cuatro", "Fuentes: Wikipedia · Fundación Sasakawa", "1956")),
               L("Dejaron de estar en guerra, pero el tratado de paz se quedó sin firmar.", ["guerra,", "tratado", "firmar."])]),
        story("hoy", "Rusia y Japón", [120, 50, 1500], ["jp", "ru"], [pin(TOK, "TOKIO"), pin(KUR, "ISLAS KURILES", 0.5)],
              [sc("duo", "El último intento", a=PUT, b=ABE, na="Putin", nb="Abe", fondo="congreso")],
              [L("En dos mil dieciocho, Putin y el primer ministro japonés, Shinzo Abe, prometieron acelerar. Y ahí sigue.", ["2018,", "Putin", "Abe,", "acelerar.", "sigue."], "En 2018, Putin y el primer ministro japonés, Shinzo Abe, prometieron acelerar. Y ahí sigue.", title("El último intento", "Fuentes: nippon.com · Meduza", "2018"))],
              [who(PUT, at("hoy1", "Putin"), "Vladímir Putin", "Presidente de Rusia", "der", "explica", at("hoy1", "Shinzo")), who(ABE, at("hoy1", "Abe,"), "Shinzo Abe", "Primer ministro de Japón", "der", "saluda")]),
        story("q", "Islas Kuriles", [142, 42, 2400], ["jp", "ru"], [pin(KUR, "ISLAS KURILES")],
              [sc("kuriles", "Las cuatro islas", text="¿De quién son?")],
              [L("¿De quién crees que son? Te leo en comentarios.", ["quién", "comentarios."], card=title("¿Rusia o Japón?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇷🇺🇯🇵 Rusia y Japón todavía no han firmado la paz de la Segunda Guerra Mundial.\n\n• En 1945, la Unión Soviética ocupó cuatro islas al norte de Japón\n• En 1956 dejaron de estar en guerra, pero sin tratado de paz\n• Moscú ofreció devolver las dos más pequeñas; Japón quería las cuatro\n• En 2018, Putin y Shinzo Abe prometieron acelerar. Sigue sin firmarse\n\n¿De quién son? 👇\n\nFuentes: nippon.com, Meduza, Fundación Sasakawa, Wikipedia. Caricaturas y animaciones: G24.\n#rusia #japon #geopolitica #fronteras #g24",
}
