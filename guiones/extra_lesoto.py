# «El país que está dentro de otro país»: Lesoto
# Fuentes (25-12-2026, por el buscador): Wikipedia (History of Lesotho), South African History Online, AP (23-4-2026), Wikipedia (Lesotho Highlands Water Project)
#  12-3-1868: Moshoeshoe I pide protección británica frente a los bóers; tratado del agua de 1986; Johannesburgo bebe en buena parte agua de Lesoto
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LES, JOH = [28.2, -29.5], [28.05, -26.2]
C = "conductora"
GUION = {
    "name": "extra_lesoto",
    "cover_text": ["LESOTO, ÁFRICA", "UN PAÍS", "DENTRO DE OTRO PAÍS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [26, -32, 1700], "drift": [0, 0, 1.12], "countries": ["ls", "za"], "pins": [pin(LES, "LESOTO", 0.3)],
             "media": [sc("lesoto", "Lesoto")],
             "lines": [L("Este país está metido entero dentro de otro. Y le vende el agua.", ["país", "dentro", "otro.", "agua."])]},
    "stories": [
        story("don", "Lesoto", [26, -32, 2300], ["ls", "za"], [pin(LES, "LESOTO")],
              [sc("lesoto", "Un país rodeado", text="Rodeado por todas partes")],
              [L("Es Lesoto. Mires donde mires, alrededor solo está Sudáfrica.", ["Lesoto.", "alrededor", "Sudáfrica."], card=title("Rodeado por Sudáfrica", "Fuente: Wikipedia", "LESOTO"))]),
        story("his", "Lesoto", [26, -32, 2500], ["ls", "za"], [pin(LES, "LESOTO")],
              [sc("pergamino", "12 de marzo de 1868", titulo="PROTECTORADO", sub="El rey pide ayuda a Londres", flags=["gb"], sellos=[{"text": "1868", "t": 2}]), sc("lista", "Por eso sigue ahí", at("his2"), who=C, titulo="LESOTO", filas=[["1868: protegido", .3], ["1966: independiente", 1.3]])],
              [L("Hace siglo y medio, sus vecinos le estaban quitando las tierras. Y su rey pidió ayuda a los británicos.", ["vecinos", "tierras.", "rey", "británicos."], card=title("El rey que pidió ayuda", "Fuente: SA History Online", "1868")),
               L("Por eso nunca llegó a ser parte de Sudáfrica.", ["nunca", "parte", "Sudáfrica."])]),
        story("agu", "Lesoto", [26, -31, 2300], ["ls", "za"], [pin(LES, "LESOTO"), pin(JOH, "JOHANNESBURGO", .5)],
              [sc("lesoto", "El agua baja a Sudáfrica", agua=True)],
              [L("Tiene montañas y mucha agua. Y buena parte de lo que beben en Johannesburgo sale de allí.", ["montañas", "agua.", "beben", "Johannesburgo"], card=title("Vive de vender agua", "Fuente: AP", "DESDE 1986"))]),
        story("q", "Lesoto", [26, -32, 1700], ["ls", "za"], [pin(LES, "LESOTO")],
              [sc("lesoto", "Hay otros dos")],
              [L("Hay otros dos países así, y están en Italia. ¿Sabes cuáles son? Te leo en comentarios.", ["2", "Italia.", "cuáles", "comentarios."], "Hay otros 2 países así, y están en Italia. ¿Sabes cuáles son? Te leo en comentarios.", card=title("¿Sabes los otros dos?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Este país está metido entero dentro de otro. Y le vende el agua.\n\n• Lesoto está rodeado por completo por Sudáfrica\n• En 1868, su rey Moshoeshoe I pidió protección británica frente a los colonos que le quitaban tierras. Por eso no acabó siendo parte de Sudáfrica\n• Buena parte del agua que beben en Johannesburgo llega de sus montañas, gracias a un tratado de 1986\n\nHay otros dos países así, en Italia. ¿Sabes cuáles son? 👇\n\nFuentes: Wikipedia, South African History Online, AP. Animaciones: G24.\n#lesoto #sudafrica #africa #geografia #g24",
}
