# «El estafador que fue rey de Andorra»: Boris Skossyreff, 1934
# Fuentes (25-12-2026, por el buscador): Ara (J. Cebrián), Xataka, Wikipedia, enciclopedia.cat, Kiddle (copríncipes)
#  julio de 1934 (entre 9 y 12 días según la fuente); detenido por la Guardia Civil el 20-7; Barcelona, Madrid y expulsión a Portugal por la ley de vagos y maleantes; copríncipes desde 1278
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

AND, SEU = [1.55, 42.55], [1.46, 42.36]
GUION = {
    "name": "extra_andorra",
    "cover_text": ["ANDORRA, 1934", "EL ESTAFADOR", "QUE FUE REY"],
    "cover_cast": [{"who": "boris_skossyreff", "x": 310, "gest": "brazos"}, {"who": "guardia_civil", "x": 770, "gest": "duda"}],
    "hook": {"cam": [1.5, 42.6, 2600], "drift": [0, 0, 1.2], "countries": ["ad", "es", "fr"], "pins": [pin(AND, "ANDORRA", 0.4)],
             "media": [sc("corona", "Boris, rey de Andorra", who="boris_skossyreff", text="Boris I")],
             "lines": [L("En mil novecientos treinta y cuatro, un estafador se proclamó rey de Andorra. Y duró menos de dos semanas.", ["1934,", "estafador", "Andorra.", "semanas."], "En 1934, un estafador se proclamó rey de Andorra. Y duró menos de 2 semanas.")]},
    "stories": [
        story("pri", "Andorra", [1.55, 42.5, 6000], ["ad", "es", "fr"], [pin(AND, "ANDORRA"), pin(SEU, "LA SEU", at("pri2", "obispo"))],
              [sc("pergamino", "El pacto de 1278", titulo="PACTO DE 1278", sub="Andorra se comparte", flags=["ad"], sellos=[{"text": "DOS JEFES", "t": 2.2}]), sc("atril", "El obispo de Urgell", at("pri2"), who="obispo_urgell", fondo="ad")],
              [L("Andorra no tiene rey. Tiene dos príncipes, y ninguno es andorrano.", ["rey.", "2", "príncipes,", "andorrano."], "Andorra no tiene rey. Tiene 2 príncipes, y ninguno es andorrano.",
                 title("Un país con dos príncipes", "Fuente: enciclopedia.cat", "DESDE 1278")),
               L("Son el obispo de Urgell, en Lleida, y el presidente de Francia.", ["obispo", "Urgell,", "presidente", "Francia."])],
              [who("obispo_urgell", at("pri2", "obispo"), "El obispo de Urgell", "Copríncipe de Andorra", "der", "saluda")]),
        story("bor", "Andorra", [1.55, 42.45, 5000], ["ad", "es", "fr"], [pin(AND, "ANDORRA")],
              [sc("atril", "Boris Skossyreff", who="boris_skossyreff", fondo="ad"), sc("periodico", "La noticia", at("bor2"), titulo="ANDORRA TIENE REY", sello="BORIS I", tachar=False, sello_t=1.2)],
              [L("Entonces llegó Boris, un ruso elegante que vivía del cuento.", ["Boris,", "ruso", "cuento."], card=title("Boris I, el rey que nadie pidió", "Fuentes: Ara · Xataka", "JUL 1934")),
               L("Escribió una Constitución, la repartió por ahí y dijo que el rey era él.", ["Constitución,", "rey", "él."])],
              [who("boris_skossyreff", at("bor1", "Boris"), "Boris Skossyreff", "Estafador", "der", "explica", at("bor2"))]),
        story("fin", "La Seu d'Urgell", [1.46, 42.3, 5000], ["ad", "es"], [pin(SEU, "LA SEU")],
              [sc("duo", "El aviso", a="obispo_urgell", b="guardia_civil", na="Obispo", nb="Guardia Civil", fondo="sol"), sc("corona", "Se acabó el reinado", at("fin2"), who="boris_skossyreff", cae=1.0)],
              [L("Al obispo no le hizo gracia. Avisó a la Guardia Civil, y fueron a por él.", ["obispo", "Guardia", "Civil,"], card=title("Detenido por la Guardia Civil", "Fuentes: Ara · Xataka", "20 JUL 1934")),
               L("Lo llevaron a Barcelona, luego a Madrid, y lo echaron a Portugal por vago y maleante.", ["Barcelona,", "Madrid,", "Portugal", "vago", "maleante."])],
              [who("obispo_urgell", at("fin1", "obispo"), "El obispo de Urgell", "Copríncipe de Andorra", "der", "duda", at("fin2"))]),
        story("q", "Andorra", [1.55, 42.7, 3400], ["ad", "es", "fr"], [pin(AND, "ANDORRA")],
              [sc("corona", "Boris I de Andorra", who="boris_skossyreff")],
              [L("¿Conocías al rey de Andorra? Te leo en comentarios.", ["rey", "Andorra?", "comentarios."], card=title("¿Conocías a Boris I?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 En 1934, un estafador se proclamó rey de Andorra. Duró menos de dos semanas.\n\n• Andorra no tiene rey: tiene dos príncipes desde 1278\n• Son el obispo de Urgell y el presidente de Francia\n• El ruso Boris Skossyreff escribió una Constitución y se coronó él solo\n• La Guardia Civil lo detuvo y acabó expulsado a Portugal\n\n¿Conocías la historia? 👇\n\nFuentes: Ara, Xataka, Wikipedia, enciclopedia.cat. Caricaturas y animaciones: G24.\n#andorra #historia #curiosidades #reyes #g24",
}
