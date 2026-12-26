# «La piedra negra que dejó a España sin gasolina»
# Fuentes (26-12-2026, por el buscador): Comillas Journal of International Relations, Univ. de León (Estudios Humanísticos), USC (Minerva), Caruana y Rockoff
#  Wolframio para acero y munición; demanda alemana y compras preventivas aliadas; precio 1943: 170.000-275.000 pts/t; embargo de petróleo, enero-mayo de 1944
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GA = [-8.0, 42.6]
F = "franco_1940"
GUION = {
    "name": "extra_wolframio",
    "cover_text": ["GALICIA, 1943", "LA PIEDRA NEGRA", "QUE QUERÍA HITLER"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-5, 41.5, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GA, "GALICIA", 0.3)],
             "media": [sc("subasta95", "Todos la querían")],
             "lines": [L("Por esta piedra negra, Estados Unidos dejó a España sin gasolina.", ["piedra", "negra,", "Estados", "Unidos", "gasolina."])]},
    "stories": [
        story("que", "Galicia", [-6, 41.8, 2500], ["es"], [pin(GA, "GALICIA")],
              [sc("lista", "¿Para qué servía?", who=F, titulo="WOLFRAMIO", filas=[["Acero más duro", 2.0], ["Tanques", 3.0], ["Munición", 3.8]])],
              [L("Es wolframio. Hace durísimo el acero, y Hitler lo necesitaba para sus armas. España tenía montañas llenas.", ["wolframio.", "acero,", "Hitler", "armas.", "España"], card=title("Se llama wolframio", "Fuente: Universidad de Santiago", "SEGUNDA GUERRA MUNDIAL"))]),
        story("sub", "Galicia", [-6, 41.8, 2500], ["es"], [pin(GA, "GALICIA")],
              [sc("subasta95", "La subasta", text="Año 1943"), at("sub2", sc("periodico", "La fiebre", titulo="SUBE EL WOLFRAMIO", tachar=0, sello="OTRA VEZ", sello_t=1.0))],
              [L("Los aliados empezaron a comprarlo también. No porque les hiciera falta, sino para que no se lo llevaran los nazis.", ["aliados", "comprarlo", "falta,", "nazis."], card=title("Comprar para fastidiar", "Fuentes: Univ. Comillas · Univ. de León", "LA FIEBRE")),
               L("Y el precio se disparó.", ["precio", "disparó."])]),
        story("pet", "España", [-3.7, 40, 2300], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("surtidor95", "Enero de 1944", corta=2.6), at("pet2", sc("atril", "Franco cede", who=F, fondo="liso"))],
              [L("Franco seguía vendiéndoselo a los alemanes. Y en mil novecientos cuarenta y cuatro le cortaron el petróleo.", ["Franco", "alemanes.", "1944", "petróleo."], "Franco seguía vendiéndoselo a los alemanes. Y en 1944 le cortaron el petróleo.", card=title("Sin una gota", "Fuente: Univ. Complutense (UNISCI)", "ENERO DE 1944")),
               L("En unos meses cedió, y recortó las ventas casi del todo.", ["meses", "cedió,", "recortó", "ventas"])]),
        story("q", "España", [-3.7, 41, 2100], ["es"], [pin(GA, "GALICIA")],
              [sc("subasta95", "¿Hubo mina en tu pueblo?")],
              [L("¿Hubo mina en tu pueblo? Te leo en comentarios.", ["mina", "pueblo?", "comentarios."], card=title("¿Hubo mina en tu pueblo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛏️ Por esta piedra negra, Estados Unidos dejó a España sin gasolina.\n\n• El wolframio endurece el acero. Alemania lo necesitaba para su industria de guerra\n• Galicia, Castilla y León y Extremadura tenían ricas vetas\n• Los aliados lo compraban para que no llegara a los nazis, y el precio se disparó\n• En enero de 1944 llegó el embargo de petróleo. En mayo, Franco aceptó recortar las ventas a Alemania al mínimo\n\n¿Hubo mina en tu pueblo? 👇\n\nFuentes: Universidad Pontificia Comillas, Universidad de León, Universidad de Santiago, UNISCI. Caricaturas y animaciones: G24.\n#galicia #wolframio #franco #segundaguerramundial #g24",
}
