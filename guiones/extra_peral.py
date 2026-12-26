# «España tuvo el submarino del futuro y lo tiró»: Isaac Peral
# Fuentes (26-12-2026, por el buscador): FECYT (125 años del submarino Peral), Congreso de los Diputados, Atlas Obscura, Google Arts (Museo Naval de Cartagena), Wikipedia
#  Botado el 8-9-1888 en La Carraca (Cádiz); pruebas con éxito, junio de 1890; dictamen contrario; dejó la Armada; orden de destruirlo en 1913, no cumplida; a Cartagena en 1929; en el museo desde 2013
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CZ, CT = [-6.2, 36.5], [-0.98, 37.6]
P = "isaac_peral"
GUION = {
    "name": "extra_peral",
    "cover_text": ["CÁDIZ, 1888", "EL SUBMARINO", "QUE ESPAÑA TIRÓ"],
    "cover_cast": [{"who": P, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-4, 39, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CZ, "CÁDIZ", 0.3)],
             "media": [sc("sub98", "Cádiz, 1888", torpedo=True)],
             "lines": [L("España tuvo un submarino eléctrico que lanzaba torpedos. Y lo dejó oxidarse.", ["submarino", "eléctrico", "torpedos.", "oxidarse."])]},
    "stories": [
        story("que", "Cádiz", [-4, 38.5, 2400], ["es"], [pin(CZ, "CÁDIZ")],
              [sc("atril", "Isaac Peral", who=P, fondo="liso")],
              [L("Lo inventó un marino de Cartagena, Isaac Peral. Se botó en mil ochocientos ochenta y ocho.", ["marino", "Isaac", "Peral.", "1888."], "Lo inventó un marino de Cartagena, Isaac Peral. Se botó en 1888.", card=title("El invento de Isaac Peral", "Fuente: FECYT", "8 DE SEPTIEMBRE DE 1888"))]),
        story("pru", "Cádiz", [-4, 38.5, 2400], ["es"], [pin(CZ, "CÁDIZ")],
              [sc("sub98", "Las pruebas", torpedo=True, text="Junio de 1890"), sc("periodico", "La respuesta", at("pru2"), titulo="PROYECTO PARADO", tachar=0, sello="NO", sello_t=1.0)],
              [L("Las pruebas salieron bien, y el país lo celebró.", ["pruebas", "bien,", "celebró."], card=title("Pruebas completas", "Fuente: Congreso de los Diputados", "JUNIO DE 1890")),
               L("Pero un informe de la Marina lo tumbó. Y Peral se marchó.", ["informe", "Marina", "tumbó.", "marchó."])]),
        story("fin", "Cartagena", [-3, 38.5, 2400], ["es"], [pin(CZ, "CÁDIZ"), pin(CT, "CARTAGENA", 2.0)],
              [sc("sub98", "Abandonado", viejo=True, text="Orden de destruirlo: 1913")],
              [L("Le quitaron las piezas, y hasta ordenaron destruirlo. Se salvó de milagro.", ["piezas,", "destruirlo.", "salvó"], card=title("Condenado a la chatarra", "Fuente: Atlas Obscura", "AÑO 1913"))]),
        story("q", "Cartagena", [-3, 38.5, 2200], ["es"], [pin(CT, "CARTAGENA")],
              [sc("sub98", "Museo Naval de Cartagena")],
              [L("Hoy está en un museo, en Cartagena. ¿Lo has visto?", ["museo,", "Cartagena.", "visto?"], card=title("¿Lo has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚓ España tuvo un submarino eléctrico que lanzaba torpedos. Y lo dejó oxidarse.\n\n• Isaac Peral, marino de Cartagena, lo botó en Cádiz el 8 de septiembre de 1888\n• Las pruebas de 1890 se dieron por buenas y el Congreso lo felicitó\n• Un dictamen técnico de la Marina frenó el proyecto, y Peral dejó la Armada\n• En 1913 se ordenó destruirlo, pero no se cumplió\n• Hoy se conserva en el Museo Naval de Cartagena\n\n¿Lo has visto? 👇\n\nFuentes: FECYT, Congreso de los Diputados, Atlas Obscura. Caricaturas y animaciones: G24.\n#isaacperal #submarino #cartagena #historiadeespaña #g24",
}
