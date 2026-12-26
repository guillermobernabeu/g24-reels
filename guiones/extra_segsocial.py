# «¿Creó Franco la Seguridad Social?»
# Fuentes (26-12-2026, por el buscador): Maldita.es, Ministerio de Inclusión y Seguridad Social
#  1908 Instituto Nacional de Previsión; 1919 retiro obrero obligatorio; 1931-32 accidentes; 1942 seguro de enfermedad (SOE); 1947 SOVI; 1961 desempleo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, V = "franco_1940", "pensionista"
GUION = {
    "name": "extra_segsocial",
    "cover_text": ["¿VERDAD O MITO?", "LA SEGURIDAD SOCIAL", "¿LA CREÓ FRANCO?"],
    "cover_cast": [{"who": V, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("atril", "¿Fue él?", who=F, fondo="es")],
             "lines": [L("¿La Seguridad Social la creó Franco? Lo has oído mil veces, pero empezó mucho antes.", ["Seguridad", "Social", "Franco?", "antes."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("linea78", "Antes de Franco", hitos=[[1908, "Instituto de|Previsión", .3], [1919, "Retiro|obrero", 2.4], [1939, "Llega|Franco", 4.6]], marca=1)],
              [L("En mil novecientos ocho ya había un instituto para las pensiones. Y en mil novecientos diecinueve, la primera jubilación obligatoria.", ["1908", "pensiones.", "1919,", "jubilación"], "En 1908 ya había un instituto para las pensiones. Y en 1919, la primera jubilación obligatoria.", card=title("Empezó en 1908", "Fuente: Seguridad Social", "ANTES DE FRANCO"))]),
        story("fra", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Lo que sí añadió", who=F, titulo="CON FRANCO", filas=[["1942: enfermedad", .4], ["1947: vejez", 1.4], ["1961: desempleo", 2.4]])],
              [L("Durante la dictadura sí se amplió. Llegaron el seguro de enfermedad, el de vejez, y el paro.", ["dictadura", "amplió.", "enfermedad,", "vejez,", "paro."], card=title("Durante la dictadura", "Fuente: Seguridad Social", "SE AMPLIÓ"))]),
        story("fin", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "El veredicto", titulo="¿LA CREÓ FRANCO?", sello="NO, LA AMPLIÓ", sello_t=1.6, tachar=0)],
              [L("O sea, que no la inventó él. La fueron haciendo entre muchos, durante todo el siglo veinte.", ["no", "inventó", "muchos,", "siglo", "XX."], "O sea, que no la inventó él. La fueron haciendo entre muchos, durante todo el siglo XX.", card=title("La hicieron muchos", "Fuente: Maldita.es", "EL VEREDICTO"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "¿A ti te lo contaron?", who=V, fondo="liso")],
              [L("¿A ti también te lo habían contado? Te leo en comentarios.", ["contado?", "comentarios."], card=title("¿Te lo contaron?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏥 ¿La Seguridad Social la creó Franco? Lo has oído mil veces, pero empezó mucho antes.\n\n• 1908: Instituto Nacional de Previsión\n• 1919: retiro obrero, la primera pensión obligatoria\n• 1931-1932: seguro de accidentes de trabajo ampliado\n• Con la dictadura: seguro de enfermedad (1942), vejez e invalidez (1947) y desempleo (1961)\n\nNo la creó él, pero durante la dictadura sí se amplió.\n\n¿A ti también te lo habían contado? 👇\n\nFuentes: Seguridad Social, Maldita.es. Caricaturas y animaciones: G24.\n#seguridadsocial #pensiones #franco #historiadeespaña #g24",
}
