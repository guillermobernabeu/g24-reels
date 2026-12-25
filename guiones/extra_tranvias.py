# «La ciudad que dejó los tranvías vacíos»: Barcelona, marzo de 1951
# Fuentes (25-12-2026, por el buscador): Enciclopèdia Catalana, Wikipedia, Nació Digital, Historia Contemporánea (EHU), Segle XX (UB)
#  billete de 50 a 70 céntimos (en Madrid, 40); boicot del 1 al 6 de marzo; retiraron la subida; considerada de las primeras grandes protestas contra el régimen
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN, MAD = [2.17, 41.39], [-3.7, 40.42]
F, C, V = "franco_mayor", "conductora", "pensionista"
GUION = {
    "name": "extra_tranvias",
    "cover_text": ["BARCELONA, 1951", "TODOS A PIE", "CONTRA FRANCO"],
    "cover_cast": [{"who": V, "x": 300, "gest": "explica"}, {"who": C, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-1, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("tranvia", "Barcelona, 1951")],
             "lines": [L("Una ciudad entera le ganó un pulso al régimen de Franco, y solo tuvo que ir andando.", ["ciudad", "Franco,", "andando."])]},
    "stories": [
        story("sub", "Barcelona", [-1, 39.8, 3000], ["es"], [pin(BCN, "BARCELONA"), pin(MAD, "MADRID", .5)],
              [sc("tranvia", "La subida", precio="50 → 70 CÉNTIMOS"), sc("lista", "La comparación", at("sub2"), who=V, titulo="EL BILLETE", filas=[["Barcelona: 70 cts.", .4], ["Madrid: 40 cts.", 1.3]])],
              [L("Barcelona, mil novecientos cincuenta y uno. El billete de tranvía sube de cincuenta a setenta céntimos.", ["Barcelona,", "1951.", "50", "70"], "Barcelona, 1951. El billete de tranvía sube de 50 a 70 céntimos.", card=title("Sube el tranvía", "Fuente: Enciclopèdia Catalana", "1951")),
               L("En Madrid costaba cuarenta. Y la gente se hartó.", ["Madrid", "40.", "hartó."], "En Madrid costaba 40. Y la gente se hartó.")]),
        story("pie", "Barcelona", [-1, 39.8, 3200], ["es"], [pin(BCN, "BARCELONA")],
              [sc("tranvia", "Del 1 al 6 de marzo", text="Nadie se sube")],
              [L("Protestar estaba prohibido. Pero ir a pie, no.", ["prohibido.", "pie,", "no."], card=title("Prohibido protestar", "Fuentes: Enciclopèdia Catalana · Wikipedia", "MARZO 1951")),
               L("Desde el uno de marzo, los tranvías pasaban vacíos y las aceras iban llenas.", ["1", "marzo,", "vacíos", "llenas."], "Desde el 1 de marzo, los tranvías pasaban vacíos y las aceras iban llenas.")]),
        story("gan", "Barcelona", [-1, 39.8, 3000], ["es"], [pin(BCN, "BARCELONA")],
              [sc("periodico", "Seis días después", titulo="VUELVE EL PRECIO", sello="SUBIDA RETIRADA", sello_t=1.5, tachar=False), sc("atril", "El régimen cede", at("gan2"), who=F)],
              [L("Aguantaron seis días, y las autoridades quitaron la subida.", ["6", "días,", "quitaron", "subida."], "Aguantaron 6 días, y las autoridades quitaron la subida.", card=title("Retiran la subida", "Fuente: Wikipedia", "6 MAR 1951")),
               L("Fue una de las primeras grandes protestas contra Franco desde la guerra.", ["primeras", "protestas", "Franco", "guerra."])]),
        story("q", "Barcelona", [-1, 39.8, 2400], ["es"], [pin(BCN, "BARCELONA")],
              [sc("tranvia", "¿Lo haríamos hoy?")],
              [L("¿Crees que hoy haríamos algo así? Te leo en comentarios.", ["hoy", "comentarios."], card=title("¿Lo haríamos hoy?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚋 Una ciudad entera le ganó un pulso al régimen de Franco, y solo tuvo que ir andando.\n\n• Barcelona, 1951: el billete de tranvía sube de 50 a 70 céntimos. En Madrid costaba 40\n• Desde el 1 de marzo la gente dejó de subir y fue a pie\n• En seis días retiraron la subida\n• Fue una de las primeras grandes protestas contra la dictadura desde la guerra\n\n¿Lo haríamos hoy? 👇\n\nFuentes: Enciclopèdia Catalana, Wikipedia, Nació Digital. Caricaturas y animaciones: G24.\n#barcelona #tranvia #franco #historiadeespaña #g24",
}
