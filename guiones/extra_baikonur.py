# «La ciudad que Rusia alquila a otro país»: Baikonur
# Fuentes (25-12-2026, por el buscador): The Moscow Times (15-5-2025), NBC News, Space.com, RFE/RL
#  115 millones de dólares al año, contrato hasta 2050; Kazajistán negó en mayo de 2025 que se fuera a acabar antes; más de 70.000 habitantes según un artículo antiguo (no se usa)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BAI, MOS = [63.3, 45.96], [37.62, 55.75]
V = "vladimir_putin"
GUION = {
    "name": "extra_baikonur",
    "cover_text": ["KAZAJISTÁN", "RUSIA VIVE DE ALQUILER", "PARA IR AL ESPACIO"],
    "cover_cast": [{"who": V, "x": 540, "gest": "duda"}],
    "hook": {"cam": [60, 48, 1300], "drift": [0, 0, 1.12], "countries": ["kz", "ru"], "pins": [pin(BAI, "BAIKONUR", 0.3)],
             "media": [sc("cohete", "El cosmódromo de Baikonur", sale=1.8)],
             "lines": [L("Rusia paga alquiler para poder ir al espacio. Y el casero es otro país.", ["Rusia", "alquiler", "espacio.", "casero"])]},
    "stories": [
        story("urs", "Baikonur", [60, 48, 1600], ["kz", "ru"], [pin(BAI, "BAIKONUR"), pin(MOS, "MOSCÚ")],
              [sc("cohete", "La base de Gagarin", sale=None, text="Baikonur, Unión Soviética"), sc("periodico", "Se rompe la URSS", at("urs2"), titulo="ADIÓS A LA URSS", tachar=False, sello="1991")],
              [L("Desde Baikonur salió Gagarin, el primer hombre en el espacio. Era todo la Unión Soviética.", ["Baikonur", "Gagarin,", "primer", "Soviética."], card=title("La base de Gagarin", "Fuente: Space.com", "1961")),
               L("Pero la Unión Soviética se rompió, y la base se quedó en Kazajistán.", ["rompió,", "base", "Kazajistán."])]),
        story("alq", "Kazajistán", [62, 48.5, 1800], ["kz", "ru"], [pin(BAI, "BAIKONUR")],
              [sc("pergamino", "El contrato", titulo="ALQUILER", sub="115 millones de dólares al año", flags=["ru", "kz"], sellos=[{"text": "HASTA 2050", "t": 2.4}]), sc("atril", "Rusia, de inquilina", at("alq2"), who=V, fondo="liso")],
              [L("Así que Rusia la alquila. Paga ciento quince millones de dólares al año.", ["alquila.", "115", "millones", "año."], "Así que Rusia la alquila. Paga 115 millones de dólares al año.", card=title("115 millones al año", "Fuente: The Moscow Times", "CONTRATO HASTA 2050")),
               L("Y no es solo la base. En el contrato entra también la ciudad entera.", ["base.", "contrato", "ciudad", "entera."])]),
        story("fut", "Kazajistán", [60, 48, 1450], ["kz", "ru"], [pin(BAI, "BAIKONUR")],
              [sc("cohete", "Todavía le quedan años", sale=1.4, text="Contrato hasta 2050")],
              [L("El contrato dura hasta dos mil cincuenta. Y en Kazajistán hay quien pide que acabe antes.", ["contrato", "2050.", "Kazajistán", "antes."], "El contrato dura hasta 2050. Y en Kazajistán hay quien pide que acabe antes.", card=title("Hasta el año 2050", "Fuente: RFE/RL", "KAZAJISTÁN"))]),
        story("q", "Baikonur", [60, 48, 1300], ["kz", "ru"], [pin(BAI, "BAIKONUR")],
              [sc("cohete", "¿Caro o barato?", sale=1.4)],
              [L("¿Te parece caro o barato? Te leo en comentarios.", ["caro", "barato?", "comentarios."], card=title("¿Caro o barato?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚀 Rusia paga alquiler para poder ir al espacio. Y el casero es otro país.\n\n• Desde Baikonur despegó Gagarin en 1961, cuando todo era la Unión Soviética\n• Al romperse la URSS, la base quedó en Kazajistán\n• Rusia la alquila, con la ciudad incluida, por 115 millones de dólares al año, y el contrato dura hasta 2050\n• En 2025, Kazajistán negó que se fuera a terminar antes\n\n¿Caro o barato? 👇\n\nFuentes: The Moscow Times, NBC News, Space.com, RFE/RL. Caricaturas y animaciones: G24.\n#baikonur #rusia #espacio #kazajistan #g24",
}
