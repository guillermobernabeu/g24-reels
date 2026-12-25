# «La tierra que ningún país quiere»: Bir Tawil
# Fuentes (25-12-2026, por el buscador): Wikipedia, Billiken, Diario Uno
#  2.060 km²; línea recta de 1899 (paralelo 22) y línea administrativa de 1902; Egipto y Sudán quieren Hala'ib, unas diez veces mayor y con costa
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

BIR, HAL = [33.75, 21.87], [35.9, 22.6]
GUION = {
    "name": "extra_birtawil",
    "cover_text": ["ENTRE EGIPTO Y SUDÁN", "LA TIERRA", "QUE NADIE QUIERE"],
    "cover_cast": [{"who": "pescador", "x": 540, "gest": "duda"}],
    "hook": {"cam": [32, 24, 1700], "drift": [0, 0, 1.25], "countries": ["eg", "sd"], "pins": [pin(BIR, "BIR TAWIL", 0.4)],
             "media": [sc("lineas", "Bir Tawil", modo="nadie")],
             "lines": [L("Hay un trozo de tierra que ningún país del mundo quiere. Y tiene una explicación.", ["ningún", "país", "explicación."])]},
    "stories": [
        story("don", "Egipto y Sudán", [33.9, 22.0, 4200], ["eg", "sd"], [pin(BIR, "BIR TAWIL")],
              [sc("caravana", "Desierto de Nubia")],
              [L("Se llama Bir Tawil. Está entre Egipto y Sudán, y es más grande que toda Guipúzcoa.", ["Bir", "Tawil.", "Egipto", "Sudán,", "Guipúzcoa."], card=title("Más de 2.000 km² sin dueño", "Fuente: Wikipedia"))]),
        story("lin", "La primera raya", [34.4, 22.2, 3600], ["eg", "sd"], [pin(BIR, "BIR TAWIL"), pin(HAL, "HALA'IB", at("lin2", "Halaib"))],
              [sc("caravana", "La frontera de Egipto y Sudán"), sc("lineas", "La raya de 1899", at("lin1", "primera"), modo="eg"), sc("lineas", "La raya de 1902", at("lin2"), modo="sd")],
              [L("Los británicos dibujaron aquí dos fronteras. La primera, en mil ochocientos noventa y nueve, era una línea recta.", ["británicos", "2", "1899,", "recta."],
                 "Los británicos dibujaron aquí 2 fronteras. La primera, en 1899, era una línea recta.", title("Dos rayas para la misma frontera", "Fuentes: Wikipedia · Diario Uno", "1899 – 1902")),
               L("Tres años después hicieron otra con curvas. Y cambió de manos una zona llamada Halaib.", ["3", "curvas.", "Halaib."], "3 años después hicieron otra con curvas. Y cambió de manos una zona llamada Halaib.")]),
        story("hal", "Hala'ib", [35.6, 22.4, 4000], ["eg", "sd"], [pin(BIR, "BIR TAWIL"), pin(HAL, "HALA'IB")],
              [sc("lineas", "La zona que quieren los dos", modo="eg", text="Hala'ib tiene mar")],
              [L("Halaib es diez veces mayor y tiene costa en el mar Rojo. Los dos países la quieren.", ["10", "mar", "Rojo.", "quieren."], "Halaib es 10 veces mayor y tiene costa en el mar Rojo. Los 2 países la quieren.",
                 title("Todos quieren la que tiene mar", "Fuentes: Wikipedia · Billiken"))]),
        story("tra", "La trampa", [34.4, 22.2, 3800], ["eg", "sd"], [pin(BIR, "BIR TAWIL"), pin(HAL, "HALA'IB")],
              [sc("lineas", "Lo que dice Egipto", modo="eg"), sc("lineas", "Lo que dice Sudán", at("tra1", "Sudán"), modo="sd"), sc("lineas", "Y Bir Tawil, de nadie", at("tra2"), modo="nadie", text="De nadie")],
              [L("Egipto defiende la línea recta. Sudán, la de las curvas. Y en las dos, quien pide Halaib renuncia a Bir Tawil.", ["Egipto", "recta.", "Sudán,", "curvas.", "renuncia"],
                 card=title("Si pides una, pierdes la otra", "Fuente: Wikipedia")),
               L("Por eso nadie la reclama. Si lo hicieran, perderían la buena.", ["nadie", "perderían"])]),
        story("q", "Bir Tawil", [33, 23.5, 2300], ["eg", "sd"], [pin(BIR, "BIR TAWIL")],
              [sc("caravana", "Bir Tawil")],
              [L("¿Te irías a vivir a una tierra sin país? Te leo en comentarios.", ["tierra", "país?", "comentarios."], card=title("¿Vivirías aquí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏜️ Hay un trozo de tierra que ningún país del mundo quiere: Bir Tawil, entre Egipto y Sudán.\n\n• Mide más de 2.000 km²\n• Los británicos dibujaron dos fronteras distintas, en 1899 y 1902\n• Los dos países quieren Hala'ib, que es mucho mayor y tiene mar\n• Quien reclama Hala'ib tiene que renunciar a Bir Tawil\n\n¿Vivirías allí? 👇\n\nFuentes: Wikipedia, Billiken, Diario Uno. Mapa esquemático. Caricaturas y animaciones: G24.\n#birtawil #egipto #sudan #fronteras #curiosidades #g24",
}
