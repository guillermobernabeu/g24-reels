# «Así perdió España el Sáhara», 1975-1976
# Fuentes (25-12-2026, por el buscador): El Debate, El Orden Mundial, Ministerio de Defensa, Universidad de La Laguna, El Independiente
#  2-11-1975 Juan Carlos en El Aaiún; 6-11 Marcha Verde (unas 350.000 personas); 14-11 Acuerdos de Madrid; 20-11 muere Franco; 26-2-1976 salida española
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

AAI, MAD = [-13.2, 27.15], [-3.70, 40.42]
GUION = {
    "name": "extra_sahara",
    "cover_text": ["NOVIEMBRE DE 1975", "ASÍ PERDIÓ ESPAÑA", "EL SÁHARA"],
    "cover_cast": [{"who": "hassan_ii", "x": 310, "gest": "explica"}, {"who": "juan_carlos", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-11, 29.5, 1700], "drift": [0, 0, 1.2], "countries": ["es", "eh"], "pins": [pin(AAI, "EL AAIÚN", 0.4)],
             "media": [sc("fortin", "Sáhara español, 1975", text="1975")],
             "lines": [L("Hace cincuenta y un años, este desierto era una provincia de España.", ["51", "desierto", "España."], "Hace 51 años, este desierto era una provincia de España.")]},
    "stories": [
        story("ter", "Sáhara español", [-13, 25.5, 2200], ["eh"], [pin(AAI, "EL AAIÚN")],
              [sc("caravana", "El Sáhara español")],
              [L("Era el Sáhara español, un territorio más grande que media España.", ["Sáhara", "media", "España."], card=title("Una provincia española en el desierto", "Fuente: Universidad de La Laguna", "1975"))]),
        story("rey", "Marruecos", [-9, 30.5, 1900], ["eh", "ma"], [pin([-6.84, 34.02], "RABAT")],
              [sc("cama", "Franco, enfermo"), sc("atril", "Hassan II, rey de Marruecos", at("rey1", "rey"), who="hassan_ii", fondo="ma"), sc("marcha", "La Marcha Verde", at("rey2"))],
              [L("En noviembre de mil novecientos setenta y cinco, Franco se estaba muriendo. Y el rey de Marruecos, Hassan Segundo, aprovechó el momento.", ["1975,", "Franco", "Hassan", "II,"],
                 "En noviembre de 1975, Franco se estaba muriendo. Y el rey de Marruecos, Hassan II, aprovechó el momento.", title("Hassan II lanza la Marcha Verde", "Fuentes: El Orden Mundial · El Debate", "6 NOV 1975")),
               L("Reunió a unas trescientas cincuenta mil personas para entrar andando en el Sáhara. Fue la Marcha Verde.", ["350.000", "andando", "Verde."],
                 "Reunió a unas 350.000 personas para entrar andando en el Sáhara. Fue la Marcha Verde.")],
              [who("franco_mayor", at("rey1", "Franco"), "Francisco Franco", "Dictador de España", "izq", "quieto", at("rey1", "Hassan")), who("hassan_ii", at("rey1", "Hassan"), "Hassan II", "Rey de Marruecos", "der", "senala")]),
        story("jua", "El Aaiún", [-12, 28.5, 2300], ["eh", "es"], [pin(AAI, "EL AAIÚN")],
              [sc("duo", "La visita del príncipe", a="juan_carlos", b="soldado_es", na="Juan Carlos", nb="Ejército", fondo="sol")],
              [L("Días antes, el príncipe Juan Carlos había volado allí para dar ánimos a los soldados españoles.", ["Juan", "Carlos", "soldados"], card=title("El príncipe visita a las tropas", "Fuentes: El Debate · El Independiente", "2 NOV 1975"))],
              [who("juan_carlos", at("jua1", "Juan"), "Juan Carlos de Borbón", "Príncipe en 1975", "der", "saluda")]),
        story("acu", "Madrid", [-8, 33.5, 1700], ["es", "ma", "mr", "eh"], [pin(MAD, "MADRID")],
              [sc("pergamino", "Los Acuerdos de Madrid", titulo="ACUERDOS DE MADRID", sub="14 de noviembre de 1975", flags=["es", "ma"], sellos=[{"text": "FIRMADO", "t": 2.0}]),
               sc("barcos", "España se va, febrero de 1976", at("acu2"), tierra="arena")],
              [L("Pero España acabó pactando. El catorce de noviembre dejó el territorio en manos de Marruecos y Mauritania.", ["pactando.", "14", "Marruecos", "Mauritania."],
                 "Pero España acabó pactando. El 14 de noviembre dejó el territorio en manos de Marruecos y Mauritania.", title("España entrega el Sáhara", "Fuentes: Defensa · El Debate", "14 NOV 1975")),
               L("Franco murió seis días después. Y en febrero se fueron los últimos soldados.", ["6", "febrero", "últimos"], "Franco murió 6 días después. Y en febrero se fueron los últimos soldados.")]),
        story("hoy", "Sáhara Occidental", [-12.5, 26.5, 2100], ["eh"], [pin(AAI, "EL AAIÚN")],
              [sc("urna", "El referéndum prometido")],
              [L("Medio siglo después, sigue sin resolverse. A los saharauis les prometieron un referéndum que nunca se ha hecho.", ["Medio", "referéndum", "nunca"], card=title("El referéndum que nunca llegó", "Fuentes: Univ. de Cádiz · ONU", "HOY"))]),
        story("q", "Sáhara Occidental", [-9, 31, 1700], ["es", "eh"], [pin(AAI, "EL AAIÚN")],
              [sc("caravana", "Sáhara Occidental")],
              [L("¿Hizo bien España en irse así? Te leo en comentarios.", ["España", "irse", "comentarios."], card=title("¿Hizo bien España?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏜️ Hace 51 años, este desierto era una provincia de España.\n\n• 6 de noviembre de 1975: Marruecos lanza la Marcha Verde con unas 350.000 personas\n• 14 de noviembre: España firma los Acuerdos de Madrid\n• Febrero de 1976: se van los últimos soldados\n• El referéndum prometido a los saharauis nunca se ha hecho\n\n¿Hizo bien España en irse así? 👇\n\nFuentes: El Orden Mundial, El Debate, Ministerio de Defensa, Universidad de La Laguna. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): @CRED@.\n#sahara #marchaverde #marruecos #españa #historia #g24",
}
