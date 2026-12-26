# «El mayor escándalo de dinero del franquismo»
# Fuentes (26-12-2026, por el buscador): Economist & Jurist, Libertad Digital, Univ. de Wisconsin (S. Payne), Lifeder
#  Matesa, Pamplona, telares sin lanzadera; pedidos hinchados con sus propias filiales para cobrar créditos del Banco de Crédito Industrial; salta en agosto de 1969; crisis de Gobierno el 29-10-1969; condena en 1975
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAM = [-1.64, 42.81]
V, F = "vila_reyes", "franco_mayor"
GUION = {
    "name": "extra_matesa",
    "cover_text": ["ESPAÑA, 1969", "SE VENDÍA A SÍ MISMO", "Y COBRABA DEL ESTADO"],
    "cover_cast": [{"who": V, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 41, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAM, "PAMPLONA", 0.3)],
             "media": [sc("telar86", "Matesa, 1969", dinero=True)],
             "lines": [L("Un empresario se vendía sus máquinas a sí mismo. Y el Estado de Franco le pagaba.", ["empresario", "sí", "mismo.", "Franco", "pagaba."])]},
    "stories": [
        story("que", "España", [-1, 41, 2900], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("atril", "Juan Vilá Reyes", who=V, fondo="liso")],
              [L("Se llamaba Juan Vilá Reyes. Su empresa, Matesa, fabricaba telares en Pamplona.", ["Vilá", "Reyes.", "Matesa,", "telares", "Pamplona."], card=title("La empresa modelo", "Fuente: Economist & Jurist", "MATESA"))]),
        story("tru", "España", [-1, 41, 2900], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("lista", "El truco", who=V, titulo="EL TRUCO", filas=[["Pido un crédito", .4], ["Vendo fuera", 1.4], ["El cliente soy yo", 2.4]]), sc("telar86", "Compradores de mentira", at("tru2"), text="Pedidos hinchados")],
              [L("El Estado daba créditos por vender en el extranjero.", ["Estado", "créditos", "extranjero."], card=title("El cliente era él", "Fuente: Univ. de Wisconsin", "EL TRUCO")),
               L("Pero muchos de esos compradores eran empresas suyas.", ["compradores", "empresas", "suyas."])]),
        story("esc", "España", [-1, 41, 2900], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("periodico", "Agosto de 1969", titulo="EL CASO MATESA", sello="ESCÁNDALO", sello_t=1.2, tachar=0), sc("atril", "Franco", at("esc2"), who=F, fondo="liso")],
              [L("Lo denunció el jefe de Aduanas. Y el escándalo salió en los periódicos, algo rarísimo en la dictadura.", ["Aduanas.", "escándalo", "periódicos,", "dictadura."], card=title("El escándalo del régimen", "Fuente: Libertad Digital", "AGOSTO DE 1969")),
               L("Franco cambió medio Gobierno ese mismo otoño.", ["Franco", "Gobierno", "otoño."])]),
        story("q", "España", [-1, 41, 2200], ["es"], [pin(PAM, "PAMPLONA")],
              [sc("telar86", "¿Te suena?", dinero=True)],
              [L("¿Te suena esta historia de algo? Te leo en comentarios.", ["suena", "comentarios."], card=title("¿Te suena?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💸 Un empresario se vendía sus máquinas a sí mismo. Y el Estado de Franco le pagaba.\n\n• Matesa, de Juan Vilá Reyes, fabricaba telares sin lanzadera en Pamplona\n• Cobraba créditos oficiales a la exportación con pedidos hinchados, muchos hechos por sus propias filiales\n• El caso estalló en agosto de 1969, y en octubre hubo cambio de Gobierno\n• En 1975 la Audiencia de Madrid lo condenó por estafa y falsedad. Él negó haber actuado mal\n\n¿Te suena esta historia de algo? 👇\n\nFuentes: Economist & Jurist, Libertad Digital, Universidad de Wisconsin. Caricaturas y animaciones: G24.\n#matesa #franquismo #historiadeespaña #dinero #g24",
}
