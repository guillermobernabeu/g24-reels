# «El himno que nadie canta»: por qué el himno de España no tiene letra
# Fuentes (25-12-2026, por el buscador): BBC vía Canal 26, Goal, Classic FM, El Tiempo, Cooperativa, Christian Science Monitor, thinkSPAIN
#  Marcha Granadera, 1761; letra de Pemán durante la dictadura; concurso del COE en 2007; se filtra el 11-1-2008, la retiran el 16-1-2008 por falta de consenso (gala prevista el 21-1 con Plácido Domingo); autor Paulino Cubero, en paro
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
P = "jose_maria_peman"
GUION = {
    "name": "extra_himno",
    "cover_text": ["ESPAÑA", "UN HIMNO MUDO", "¿POR QUÉ NO TIENE LETRA?"],
    "cover_cast": [{"who": "jugador_es", "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("fila", "Suena el himno")],
             "lines": [L("El himno de España no tiene letra. Y mira que lo han intentado.", ["himno", "España", "letra.", "intentado."])]},
    "stories": [
        story("mar", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("partitura", "La Marcha Granadera", text="Marcha Granadera, 1761")],
              [L("Nació como una marcha militar. Era música para desfilar, no para cantar.", ["marcha", "militar.", "desfilar,", "cantar."], card=title("Una marcha militar", "Fuente: Goal", "1761"))]),
        story("dic", "España", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("partitura", "José María Pemán", who=P, letra=["Viva España…"]), sc("partitura", "Llega la democracia", at("dic2"), letra=["La letra de Pemán"], tacha=1.2)],
              [L("En la dictadura de Franco se cantaba una letra, la del escritor José María Pemán.", ["Franco", "letra,", "escritor", "Pemán."], card=title("La letra de Pemán", "Fuente: BBC", "LA DICTADURA")),
               L("Con la democracia se quedó la música, y la letra se quitó.", ["democracia", "música,", "letra", "quitó."])]),
        story("con", "Madrid", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "El plan de 2008", who="conductora", titulo="LETRA NUEVA", filas=[["Un concurso", .4], ["Un ganador en paro", 1.6], ["Plácido Domingo", 2.8]]), sc("partitura", "16 de enero de 2008", at("con2"), letra=["La letra nueva"], tacha=1.8)],
              [L("En dos mil siete hubo un concurso. Ganó un hombre en paro, y la iba a cantar Plácido Domingo.", ["2007", "concurso.", "paro,", "Plácido"], "En 2007 hubo un concurso. Ganó un hombre en paro, y la iba a cantar Plácido Domingo.", card=title("Un concurso para la letra", "Fuentes: El Tiempo · thinkSPAIN", "2007")),
               L("Pero se filtró antes de tiempo, no gustó, y la retiraron sin estrenarla.", ["filtró", "gustó,", "retiraron", "estrenarla."])]),
        story("hoy", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("fila", "Hoy, en los partidos", text="Unos tararean, otros callan")],
              [L("Por eso, en los partidos, unos tararean y otros se quedan callados.", ["partidos,", "tararean", "callados."], card=title("El lolo lolo", "G24", "HOY"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("partitura", "¿Con letra o sin letra?")],
              [L("¿Tú le pondrías letra? Te leo en comentarios.", ["letra?", "comentarios."], card=title("¿Con letra o sin letra?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎵 El himno de España no tiene letra. Y mira que lo han intentado.\n\n• Nació como marcha militar: ya se conocía en 1761 como Marcha Granadera\n• En la dictadura se cantaba una letra de José María Pemán, que se quitó con la democracia\n• En 2007 hubo un concurso para una letra nueva. Se filtró, no hubo consenso y la retiraron el 16 de enero de 2008, sin estrenarla\n\n¿Tú le pondrías letra? 👇\n\nFuentes: BBC, Goal, El Tiempo, thinkSPAIN. Caricaturas y animaciones: G24.\n#himno #españa #seleccion #historia #g24",
}
