# «El inventor del Talgo entregó Bilbao»: Alejandro Goicoechea
# Fuentes (25-12-2026, por el buscador): Labayru Fundazioa, elDiario.es, Wikipedia, Fundación de los Ferrocarriles Españoles
#  Goicoechea coordinaba las obras del Cinturón de Hierro; se pasó el 27-02-1937 con planos (obra al 40 %); la línea cae en junio de 1937, en dos días; Talgo: Tren Articulado Ligero Goicoechea Oriol, empresa de 1942
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BIL = [-3.7, 40.42], [-2.93, 43.26]
G = "goicoechea"
GUION = {
    "name": "extra_talgo",
    "cover_text": ["EL INVENTOR DEL TALGO", "EL HOMBRE", "QUE ENTREGÓ BILBAO"],
    "cover_cast": [{"who": G, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.4, 40.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BIL, "BILBAO", 0.3)],
             "media": [sc("talgo", "El Talgo"), sc("muralla", "Bilbao, 1937", at("intro1", "antes"))],
             "lines": [L("El inventor del tren Talgo hizo algo antes: entregó los planos de las defensas de Bilbao.", ["Talgo", "planos", "Bilbao."])]},
    "stories": [
        story("cin", "Bilbao", [-3, 41.4, 3600], ["es"], [pin(BIL, "BILBAO")],
              [sc("muralla", "El Cinturón de Hierro", text="Búnkeres y trincheras"), sc("atril", "El ingeniero", at("cin2"), who=G, fondo="liso")],
              [L("En plena Guerra Civil, Bilbao se rodeó de búnkeres y trincheras: el Cinturón de Hierro.", ["Bilbao", "búnkeres", "Cinturón", "Hierro."], card=title("Una muralla para Bilbao", "Fuente: Labayru Fundazioa", "1936 – 1937")),
               L("Uno de los que dirigía la obra era un ingeniero, Alejandro Goicoechea.", ["ingeniero,", "Alejandro", "Goicoechea."])]),
        story("pas", "Bilbao", [-3, 41.4, 3400], ["es"], [pin(BIL, "BILBAO")],
              [sc("pergamino", "27 de febrero de 1937", titulo="PLANOS DE LA DEFENSA", sub="Cinturón de Hierro", flags=[], sellos=[{"text": "ENTREGADO", "t": 1.8}]), sc("muralla", "Junio de 1937", at("pas2"), rota=2.2)],
              [L("En febrero de mil novecientos treinta y siete se pasó al bando de Franco, con los planos y los puntos débiles.", ["1937", "Franco,", "planos", "débiles."], "En febrero de 1937 se pasó al bando de Franco, con los planos y los puntos débiles.", card=title("Se fue con los planos", "Fuentes: elDiario.es · Labayru Fundazioa", "FEB 1937")),
               L("La obra estaba a medias. En junio atacaron, y cayó en dos días.", ["medias.", "junio", "2", "días."], "La obra estaba a medias. En junio atacaron, y cayó en 2 días.", card=title("Cayó en dos días", "Fuente: Wikipedia", "JUN 1937"))]),
        story("tal", "España", [-3.4, 39.8, 2700], ["es"], [pin(MAD, "MADRID"), pin(BIL, "BILBAO", 0.4)],
              [sc("talgo", "Bajo, ligero y rápido"), sc("lista", "Qué significa Talgo", at("tal2"), who=G, titulo="TALGO", filas=[["Tren Articulado", .3], ["Ligero", 1.1], ["Goicoechea", 1.7], ["Oriol", 2.4]])],
              [L("Cinco años después, montó la empresa de un tren distinto: más bajo y mucho más ligero.", ["5", "empresa", "bajo", "ligero."], "5 años después, montó la empresa de un tren distinto: más bajo y mucho más ligero.", card=title("Un tren bajo y ligero", "Fuente: Fundación de los Ferrocarriles", "1942")),
               L("La g y la o de Talgo son de Goicoechea y de Oriol, el que puso el dinero.", ["Talgo", "Goicoechea", "Oriol,", "dinero."], card=title("Su apellido va en el nombre", "Fuente: Fundación de los Ferrocarriles", "TALGO"))]),
        story("q", "España", [-3.4, 40.4, 2400], ["es"], [pin(BIL, "BILBAO")],
              [sc("talgo", "El Talgo", solo=True)],
              [L("¿Lo sabías cuando te subiste a un Talgo? Te leo en comentarios.", ["sabías", "Talgo?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚄 El inventor del tren Talgo hizo algo antes: entregó los planos de las defensas de Bilbao.\n\n• En la Guerra Civil, Bilbao se rodeó de búnkeres: el Cinturón de Hierro\n• En febrero de 1937, Alejandro Goicoechea, que dirigía parte de la obra, se pasó al bando de Franco con los planos\n• En junio, la línea cayó en dos días. La obra estaba sin terminar\n• En 1942 fundó Talgo: Tren Articulado Ligero Goicoechea Oriol\n\n¿Lo sabías? 👇\n\nFuentes: Labayru Fundazioa, elDiario.es, Wikipedia, Fundación de los Ferrocarriles Españoles. Caricaturas y animaciones: G24.\n#talgo #bilbao #guerracivil #historiadeespaña #g24",
}
