# «Los billetes que dejaron de valer»
# Fuentes (26-12-2026, por el buscador): Público, elDiario.es, Vozpópuli, Universidad de Salamanca (revista)
#  decreto de 12-11-1936: sin valor los billetes puestos en circulación después del 18-7-1936; había que entregarlos y daban un recibo; nunca se devolvió; el Gobierno reconoce a los afectados con declaraciones de reparación
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, P = "franco_1940", "pensionista"
GUION = {
    "name": "extra_dinerorojo",
    "cover_text": ["ESPAÑA, 1939", "TUS AHORROS", "YA NO VALEN NADA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("billete79", "Billetes de la República", sello=2.6)],
             "lines": [L("Imagina que acaba una guerra, y los billetes que guardas en casa ya no valen nada.", ["guerra,", "billetes", "casa", "nada."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco", who=F, fondo="liso"), sc("billete79", "Desde el 18 de julio de 1936", at("que2"), sello=1.6)],
              [L("Pasó en España, al ganar Franco. En la guerra cada bando tenía sus billetes.", ["España,", "Franco.", "bando", "billetes."], card=title("Dos bandos, dos pesetas", "Fuente: Univ. de Salamanca", "GUERRA CIVIL")),
               L("Y él anuló los que hizo la República durante la guerra.", ["anuló", "República", "guerra."])]),
        story("rec", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("recibo79", "Dinero por un papel", text="Un recibo a cambio")],
              [L("Había que entregarlos. A muchas familias les dieron un recibo, y poco más.", ["entregarlos.", "familias", "recibo,"], card=title("A cambio, un recibo", "Fuente: Público", "POSGUERRA"))]),
        story("hoy", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Siguen con el recibo", who=P, fondo="liso"), sc("pergamino", "Hoy", at("hoy2"), titulo="RECONOCIMIENTO", sub="Pero sin dinero", flags=["es"], sello="VÍCTIMA", sello_t=1.6)],
              [L("Ese dinero no lo recuperaron. Aún hay nietos que guardan el recibo.", ["dinero", "recuperaron.", "nietos", "recibo."], card=title("Nunca volvió", "Fuentes: Público · elDiario.es", "EL DINERO ROJO")),
               L("El Gobierno los ha reconocido como víctimas, pero sin devolverles el dinero.", ["Gobierno", "víctimas,", "sin", "dinero."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("recibo79", "¿Lo guardaban en tu casa?")],
              [L("¿En tu casa guardan alguno de esos billetes? Te leo en comentarios.", ["casa", "billetes?", "comentarios."], card=title("¿Queda alguno en casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💸 Imagina que acaba una guerra, y los billetes que guardas en casa ya no valen nada.\n\n• En la Guerra Civil, cada bando tenía sus propios billetes\n• Franco anuló los que la República puso en circulación después del 18 de julio de 1936\n• Había que entregarlos, y a muchas familias les dieron solo un recibo\n• Es lo que se conoce como «dinero rojo», y sus descendientes aún lo reclaman\n\n¿En tu casa guardan alguno? 👇\n\nFuentes: Universidad de Salamanca, Público, elDiario.es. Caricaturas y animaciones: G24.\n#historiadeespaña #guerracivil #peseta #franco #g24",
}
