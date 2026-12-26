# «La pelea que atrasó los relojes de Europa»: Serbia y Kosovo, 2018
# Fuentes (26-12-2026, por el buscador): ENTSO-E vía NPR, National Geographic, Reuters, Phys.org
#  Casi 6 minutos, desde mediados de enero hasta marzo de 2018; unos 25 países, de España a Turquía; 113 GWh; frecuencia media 49,996 Hz en vez de 50
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PR, BE = [21.17, 42.66], [20.46, 44.8]
GUION = {
    "name": "extra_relojes",
    "cover_text": ["EUROPA, 2018", "LOS RELOJES", "SE ATRASARON"],
    "hook": {"cam": [14, 43, 1500], "drift": [0, 0, 1.12], "countries": ["rs"], "pins": [pin(PR, "KOSOVO", 0.3)],
             "media": [sc("relojes102", "Marzo de 2018")],
             "lines": [L("Una pelea entre dos vecinos atrasó seis minutos los relojes de media Europa.", ["pelea", "seis", "minutos", "relojes", "Europa."])]},
    "stories": [
        story("que", "Europa", [14, 42, 1500], ["rs"], [pin(PR, "KOSOVO")],
              [sc("relojes102", "El horno, no el móvil", text="Los enchufados se atrasan")],
              [L("Pasó en dos mil dieciocho, de España a Turquía. Se retrasaban los del horno y los despertadores enchufados.", ["2018,", "España", "Turquía.", "horno", "enchufados."], "Pasó en 2018, de España a Turquía. Se retrasaban los del horno y los despertadores enchufados.", card=title("Seis minutos tarde", "Fuente: National Geographic", "ENERO A MARZO DE 2018"))]),
        story("red", "Europa", [14, 42, 1500], ["rs"], [pin(PR, "KOSOVO")],
              [sc("red102", "Una sola red", text="Al ritmo de la corriente")],
              [L("Esos relojes cuentan el tiempo con el ritmo de la corriente. Y casi toda Europa comparte la misma red.", ["ritmo", "corriente.", "Europa", "red."], card=title("Todos enchufados a lo mismo", "Fuente: ENTSO-E, vía NPR", "CÓMO FUNCIONA"))]),
        story("pel", "Kosovo", [20.8, 42.5, 2500], ["rs"], [pin(PR, "PRISTINA"), pin(BE, "BELGRADO")],
              [sc("red102", "Faltaba luz", text="Serbia y Kosovo")],
              [L("Kosovo gastaba más luz de la que producía. Serbia tenía que compensarlo, y no lo hizo. Toda la red fue más lenta.", ["Kosovo", "luz", "Serbia", "compensarlo,", "lenta."], card=title("Serbia y Kosovo no se hablan", "Fuente: Reuters", "EL MOTIVO"))]),
        story("q", "Europa", [14, 42, 1500], ["rs"], [pin(PR, "KOSOVO")],
              [sc("relojes102", "¿Y el tuyo?")],
              [L("¿Se te atrasó el horno? Te leo en comentarios.", ["horno?", "comentarios."], card=title("¿Se te atrasó el horno?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⏰ Una pelea entre dos vecinos atrasó seis minutos los relojes de media Europa.\n\n• Entre enero y marzo de 2018 se retrasaron los relojes que cuentan el tiempo con la corriente: hornos, radios, despertadores enchufados\n• Afectó a unos 25 países, de España a Turquía, porque comparten la misma red eléctrica\n• Según ENTSO-E, Kosovo consumía más de lo que generaba y Serbia, que debía compensarlo, no lo hizo\n• Los móviles y los relojes de pilas siguieron en hora\n\n¿Se te atrasó el horno? 👇\n\nFuentes: ENTSO-E (vía NPR), National Geographic, Reuters. Animaciones: G24.\n#kosovo #serbia #europa #curiosidades #g24",
}
