# «Lo que cambia en tu bolsillo en 2027» (publicar el 1 o 2 de enero de 2027)
# Fuentes (25-12-2026, por el buscador):
#  SMI: aprobado el 17-11-2026, RD 1013/2026: 1.286 € x 14 (antes 1.221 €; +65 €) (El Boletín, El Cronista, Audiolís)
#  Pensiones contributivas +3,5 %: RDL 46/2026 (BOE 16-12-2026), convalidado el 22-12-2026 (La Moncloa, El Diario de Madrid)
#  MEI del 0,9 al 1 %: con base de 1.500 € el trabajador pasa de 2,25 a 2,55 € al mes (Diario de Avisos)
#  Gasolina: RDL 49/2026, de 20 a 15 cént/l hasta el 31-01-2027 (Motorpasión, El Diario de Madrid)
#  Cálculo propio: 1.000 € + 3,5 % = 1.035 €
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title

MAD = [-3.7, 40.42]
CAM, JUB = "camarera", "pensionista"
SMI = dict(titulo="SALARIO MÍNIMO", de=1221, a=1286, who=CAM, nota="Al mes, en 14 pagas")
GUION = {
    "name": "extra_bolsillo",
    "cover_text": ["DESDE EL 1 DE ENERO", "TU BOLSILLO", "4 COSAS QUE CAMBIAN"],
    "cover_cast": [{"who": CAM, "x": 320, "gest": "duda"}, {"who": JUB, "x": 760, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40.2, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("lista", "Lo que cambia en enero", who=CAM, titulo="ENERO 2027", filas=[["Salario mínimo", .6], ["Pensiones", 1.2], ["Tu nómina", 1.8], ["Gasolina", 2.4]])],
             "lines": [L("El uno de enero cambian cuatro cosas en tu bolsillo. Te las cuento rápido.", ["1", "4", "bolsillo.", "rápido."], "El 1 de enero cambian 4 cosas en tu bolsillo. Te las cuento rápido.")]},
    "stories": [
        story("smi", "España", [-3.7, 40, 2600], ["es"], [pin(MAD, "MADRID")], [sc("nomina", "El salario mínimo", **SMI), sc("nomina", "La subida", at("smi2"), titulo="LA SUBIDA", de=0, a=65, unit="€ más", who=CAM, gest="brazos", nota="Cada mes, en 14 pagas", t0=.3)],
              [L("Uno. El salario mínimo sube a mil doscientos ochenta y seis euros al mes, en catorce pagas.", ["1.", "salario", "mínimo", "1.286", "euros"], "1. El salario mínimo sube a 1.286 euros al mes, en 14 pagas.", card=title("El salario mínimo sube 65 euros", "Fuente: Real Decreto 1013/2026", "ENE 2027")),
               L("Son sesenta y cinco euros más.", ["65", "euros"], "Son 65 euros más.")]),
        story("pen", "España", [-3.7, 40.2, 3000], ["es"], [pin(MAD, "MADRID")], [sc("nomina", "Las pensiones", titulo="PENSIONES: +3,5 %", de=1000, a=1035, who=JUB, nota="Ejemplo: pensión de 1.000 €", t0=2.8)],
              [L("Dos. Las pensiones suben un tres y medio por ciento. Si cobras mil euros, pasas a mil treinta y cinco.", ["2.", "pensiones", "3,5", "1.035."], "2. Las pensiones suben un 3,5 %. Si cobras 1.000 euros, pasas a 1.035.", card=title("Las pensiones suben un 3,5 %", "Fuentes: La Moncloa · Congreso, 22-12-2026", "ENE 2027"))]),
        story("nom", "España", [-3.7, 40, 2700], ["es"], [pin(MAD, "MADRID")], [sc("duo", "Unos trabajan, otros cobran", a=CAM, b=JUB, na="Trabaja", nb="Cobra la pensión"), sc("nomina", "Lo que te quitan", at("nom1", "Con"), titulo="PARA PENSIONES", de=2.25, a=2.55, dec=2, who=CAM, gest="duda", bueno=False, nota="Al mes, con un sueldo de 1.500 €", t0=1.4)],
              [L("Tres. Si trabajas, te quitarán un poco más para pagar esas pensiones. Con un sueldo de mil quinientos, unos treinta céntimos más al mes.", ["3.", "quitarán", "pensiones.", "1.500,", "30", "céntimos"], "3. Si trabajas, te quitarán un poco más para pagar esas pensiones. Con un sueldo de 1.500, unos 30 céntimos más al mes.", card=title("Un poco menos en la nómina", "Fuente: Diario de Avisos", "ENE 2027"))]),
        story("gas", "España", [-3.7, 40.2, 3000], ["es"], [pin(MAD, "MADRID")], [sc("surtidor", "En la gasolinera", to=50, unit="LITROS"), sc("nomina", "La ayuda a la gasolina", at("gas1", "baja"), titulo="AYUDA GASOLINA", de=20, a=15, unit="cént.", bueno=False, who="conductora", gest="brazos", nota="Por litro, hasta el 31 de enero")],
              [L("Y cuatro. La ayuda a la gasolina baja de veinte a quince céntimos por litro.", ["4.", "gasolina", "20", "15", "céntimos"], "Y 4. La ayuda a la gasolina baja de 20 a 15 céntimos por litro.", card=title("La gasolina, con menos ayuda", "Fuente: Real Decreto-ley 49/2026", "ENE 2027")),
               L("Y solo está asegurada hasta el treinta y uno de enero.", ["31", "enero."], "Y solo está asegurada hasta el 31 de enero.")]),
        story("q", "España", [-3.7, 40.2, 2000], ["es"], [pin(MAD, "ESPAÑA")], [sc("nomina", "¿Y a ti?", **SMI)],
              [L("¿Tú sales ganando o perdiendo? Te leo en comentarios.", ["ganando", "perdiendo?", "comentarios."], card=title("¿Ganas o pierdes?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💶 Lo que cambia en tu bolsillo desde el 1 de enero de 2027:\n\n1️⃣ Salario mínimo: 1.286 € al mes en 14 pagas (+65 €)\n2️⃣ Pensiones contributivas: +3,5 %\n3️⃣ Nómina: sube un poco lo que se paga para pensiones (unos 30 céntimos al mes con un sueldo de 1.500 €)\n4️⃣ Gasolina: la ayuda baja de 20 a 15 céntimos por litro, y solo hasta el 31 de enero\n\n¿Sales ganando o perdiendo? 👇\n\nFuentes: BOE (RD 1013/2026, RDL 46/2026 y RDL 49/2026), La Moncloa, Diario de Avisos. Animaciones: G24.\n#españa #dinero #salariominimo #pensiones #g24",
}
