# «El programa que convertía en héroes a los niños»
# Fuentes (26-12-2026, por el buscador): História da Educação (SciELO), MDC de la Univ. de Las Palmas, FilmAffinity
#  Operación Plus Ultra, 1963-1977; Cadena SER, Iberia y cajas de ahorros; 16 elegidos entre 7.200 casos; un mes de viaje, visita al Papa; película en 1966; según el estudio, propaganda
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, ROM = [-3.7, 40.42], [12.49, 41.9]
N, F = "nino_hero", "franco_mayor"
GUION = {
    "name": "extra_plusultra",
    "cover_text": ["RADIO, 1963", "EL PREMIO A LOS", "NIÑOS HÉROES"],
    "cover_cast": [{"who": N, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [2, 41, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("avion90", "Todos a bordo")],
             "lines": [L("Si eras un niño héroe, la radio te subía a un avión y te llevaba a ver al Papa.", ["niño", "héroe,", "radio", "avión", "Papa."])]},
    "stories": [
        story("que", "España", [2, 41, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("radio90", "Cadena SER, 1963", dice="Operación|Plus Ultra")],
              [L("Era la Operación Plus Ultra. Buscaba niños que hubieran salvado a alguien o cuidaran de su familia.", ["Plus", "Ultra.", "salvado", "cuidaran", "familia."], card=title("Se buscan héroes", "Fuente: SciELO", "DESDE 1963"))]),
        story("num", "España", [2, 41, 2700], ["es", "it"], [pin(MAD, "MADRID"), pin(ROM, "ROMA")],
              [sc("lista", "El premio", who=N, titulo="EL PREMIO", filas=[["Un mes de viaje", .4], ["Ver al Papa", 1.4], ["Una beca", 2.4]])],
              [L("Un año llegaron siete mil doscientos casos, y solo ganaron dieciséis.", ["7.200", "casos,", "16."], "Un año llegaron 7.200 casos, y solo ganaron 16.", card=title("16 entre 7.200", "Fuente: Universidad de Las Palmas", "LOS ELEGIDOS"))]),
        story("pro", "España", [2, 41, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco", who=F, fondo="liso"), sc("cine", "También en el cine", at("pro2"), titulo="PLUS ULTRA", sub="La película, 1966")],
              [L("A la dictadura le encantaba. Muchos de esos niños eran pobres, y nadie preguntaba por qué.", ["dictadura", "encantaba.", "pobres,", "qué."], card=title("Héroes y propaganda", "Fuente: SciELO", "LA OTRA CARA")),
               L("Hasta hicieron una película.", ["película."])]),
        story("q", "España", [2, 41, 2000], ["es"], [pin(MAD, "MADRID")],
              [sc("avion90", "¿Te acuerdas?")],
              [L("¿Conociste a algún niño Plus Ultra? Te leo en comentarios.", ["Plus", "Ultra?", "comentarios."], card=title("¿Conociste a alguno?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧒 Si eras un niño héroe, la radio te subía a un avión y te llevaba a ver al Papa.\n\n• La Operación Plus Ultra se emitió entre 1963 y 1977, de la mano de la Cadena SER, Iberia y las cajas de ahorros\n• Premiaba a niños por actos heroicos o por cuidar de los suyos\n• En una edición se eligió a 16 entre 7.200 casos\n• El premio era un mes de viaje y una beca\n• Un estudio lo describe como una herramienta para dar buena imagen al régimen: exaltaba a las familias, pero no las ayudaba\n\n¿Conociste a algún niño Plus Ultra? 👇\n\nFuentes: História da Educação (SciELO), Universidad de Las Palmas, FilmAffinity. Caricaturas y animaciones: G24.\n#plusultra #radio #historiadeespaña #años60 #g24",
}
