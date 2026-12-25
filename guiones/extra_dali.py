# «Dalí y el retrato de la nieta de Franco»
# Fuentes (25-12-2026, por el buscador): Fundació Gala-Salvador Dalí (catálogo razonado, obra 868), Agencia EFE en Google Arts & Culture, Album Online, Museo del Prado
#  audiencia en El Pardo, 6-1956; Retrato ecuestre de Carmen Martínez-Bordiú, 1972, óleo; regalo de Alfonso de Borbón a su mujer; Dalí se lo enseña a Franco en El Pardo en 1972; lo termina en una charla en el Prado en mayo de 1973
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAR, FIG = [-3.77, 40.52], [2.96, 42.27]
D, F = "salvador_dali", "franco_mayor"
GUION = {
    "name": "extra_dali",
    "cover_text": ["MADRID, 1972", "DALÍ PINTÓ", "A LA NIETA DE FRANCO"],
    "cover_cast": [{"who": D, "x": 300, "gest": "saluda"}, {"who": F, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAR, "EL PARDO", 0.3)],
             "media": [sc("lienzo", "Salvador Dalí", who=D, pinta=1)],
             "lines": [L("Dalí pintó a la nieta de Franco montada a caballo. Y se lo llevó en persona.", ["Dalí", "nieta", "Franco", "caballo."])]},
    "stories": [
        story("ami", "El Pardo", [-1.5, 40.2, 3000], ["es"], [pin(PAR, "EL PARDO"), pin(FIG, "FIGUERES")],
              [sc("duo", "El Pardo, junio de 1956", a=D, b=F, na="Dalí", nb="Franco")],
              [L("Se conocían de antes. En mil novecientos cincuenta y seis, Franco ya lo recibió en El Pardo.", ["antes.", "1956,", "Franco", "Pardo."], "Se conocían de antes. En 1956, Franco ya lo recibió en El Pardo.", card=title("Dalí, en El Pardo", "Fuente: Agencia EFE", "JUNIO 1956"))]),
        story("cua", "España", [-2, 40, 3300], ["es"], [pin(PAR, "EL PARDO")],
              [sc("atril", "Un encargo de boda", who=D, fondo="liso"), sc("lienzo", "El retrato", at("cua2"), text="Óleo sobre lienzo, 1972")],
              [L("En mil novecientos setenta y dos, la nieta se casó con Alfonso de Borbón, primo de Juan Carlos.", ["1972,", "nieta", "Alfonso", "Borbón,"], "En 1972, la nieta se casó con Alfonso de Borbón, primo de Juan Carlos.", card=title("El regalo del marido", "Fuente: Fundació Gala-Dalí", "1972")),
               L("Y el cuadro fue el regalo del marido.", ["cuadro", "regalo", "marido."])]),
        story("pra", "Madrid", [-3.7, 39.4, 2900], ["es"], [pin([-3.69, 40.41], "MUSEO DEL PRADO")],
              [sc("lienzo", "En el Museo del Prado", who=D, pinta=1, text="Mayo de 1973")],
              [L("Dalí lo enseñó a Franco. Pero no estaba acabado, y lo terminó en el Prado, en plena charla.", ["Franco.", "acabado,", "Prado,", "charla."], card=title("Terminado ante el público", "Fuente: Fundació Gala-Dalí", "MAYO 1973"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(PAR, "ESPAÑA")],
              [sc("lienzo", "¿Lo colgarías en casa?")],
              [L("¿Tú lo colgarías en casa? Te leo en comentarios.", ["colgarías", "casa?", "comentarios."], card=title("¿Lo colgarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎨 Dalí pintó a la nieta de Franco montada a caballo. Y se lo llevó en persona.\n\n• Franco ya había recibido a Dalí en El Pardo en junio de 1956\n• El retrato ecuestre de Carmen Martínez-Bordiú, de 1972, fue un regalo de su marido, Alfonso de Borbón\n• Dalí lo terminó en mayo de 1973, durante una charla en el Museo del Prado\n\n¿Lo colgarías en casa? 👇\n\nFuentes: Fundació Gala-Salvador Dalí, Agencia EFE, Museo del Prado. Caricaturas y animaciones: G24.\n#dali #franco #arte #historia #g24",
}
