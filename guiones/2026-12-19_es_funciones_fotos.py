# Guion G24 — Tanda España · «¿Qué es un Gobierno en funciones?» (VARIANTE CON FOTOS de 2026-12-15_es_funciones; misma voz, pieza extra, 15-12-2026 a las 13:00)
# Fuentes (consultadas el 12-12-2026):
#  Resultados 29-N (spec 05_espana_29n): PP 132 escaños; con Vox, mayoría absoluta
#  Infobae, 30-11: Sánchez dimite como secretario general del PSOE y sigue como presidente en funciones
#  Ley 50/1997 del Gobierno, art. 21: el Gobierno en funciones se limita al despacho ordinario; no puede aprobar el proyecto
#   de Presupuestos ni presentar proyectos de ley
#  BOE, Real Decreto 806/2026: las Cortes se constituyen el 23-12-2026
#  Infobae, 04-12: el presidente del Senado confía en una investidura de Feijóo «entre el 15-20 de enero»
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-15_es_funciones/creditos.txt

GUION = {'name': '2026-12-19_es_funciones_fotos',
 'hora': '13:00',
 'cover_text': ['¿QUÉ ES UN GOBIERNO', 'EN FUNCIONES?', 'EN 1 MINUTO'],
 'tempo': 1.1,
 'hook': {'cam': [-3.7, 40.0, 1600],
          'drift': [-4, 1, 1.2],
          'countries': ['es'],
          'lines': [{'text': 'Sánchez perdió las elecciones, pero sigue siendo presidente. ¿Cómo es posible?',
                     'keys': ['perdió', 'presidente.']}]},
 'stories': [{'id': 'el',
              'place': 'Elecciones 29N',
              'cam': [-3.7, 40.2, 1300],
              'countries': ['es'],
              'lines': [{'text': 'El veintinueve de noviembre ganó el PP, y con Vox suma mayoría absoluta.',
                         'caption': 'El 29 de noviembre ganó el PP, y con Vox suma mayoría absoluta.',
                         'keys': ['PP,', 'Vox', 'absoluta.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-19_es_funciones_fotos/feijoo.jpg',
                                  'credit': "Foto: European People's Party, CC BY 2.0",
                                  'label': 'ALBERTO NÚÑEZ FEIJÓO'}},
                        {'text': 'Pero hasta que haya nuevo presidente, el Gobierno sigue: está en funciones.',
                         'keys': ['nuevo', 'presidente,', 'funciones.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-19_es_funciones_fotos/sanchez.jpg',
                                  'credit': 'Foto: Pool Moncloa/Borja Puig de la Bellacasa',
                                  'label': 'PEDRO SÁNCHEZ'}}]},
             {'id': 'ley',
              'place': '¿Qué puede hacer?',
              'cam': [-3.7, 40.42, 800],
              'countries': ['es'],
              'lines': [{'text': 'Un Gobierno en funciones solo puede encargarse del día a día.',
                         'keys': ['día', 'a', 'día.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-19_es_funciones_fotos/consejo.jpg',
                                  'credit': 'Foto: Pool Moncloa/Borja Puig de la Bellacasa',
                                  'label': 'CONSEJO DE MINISTROS'}},
                        {'text': 'No puede aprobar presupuestos ni enviar leyes nuevas al Congreso.',
                         'keys': ['presupuestos', 'leyes'],
                         'card': {'type': 'stat',
                                  'title': 'Gobierno en funciones (Ley del Gobierno, art. 21)',
                                  'rows': [['SÍ', 'Gestión del día a día'], ['NO', 'Presupuestos'], ['NO', 'Leyes nuevas']],
                                  'note': 'Ley 50/1997, del Gobierno'}}]},
             {'id': 'cal',
              'place': 'El calendario',
              'cam': [-3.7, 40.42, 1100],
              'countries': ['es'],
              'pins': [{'lon': -3.7, 'lat': 40.42, 'label': 'CONGRESO', 'sub': 'Madrid', 'at': 0.5}],
              'lines': [{'text': 'El veintitrés de diciembre se forman las nuevas Cortes, y después el Rey consulta a los partidos.',
                         'caption': 'El 23 de diciembre se forman las nuevas Cortes, y después el Rey consulta a los partidos.',
                         'keys': ['23', 'Cortes,', 'Rey'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-19_es_funciones_fotos/rey.jpg',
                                  'credit': 'Foto: Palácio do Planalto, CC BY 2.0',
                                  'label': 'FELIPE VI'}},
                        {'text': 'Y la investidura de Feijóo se espera para mediados de enero.',
                         'keys': ['Feijóo', 'enero.'],
                         'card': {'type': 'news',
                                  'outlet': 'Infobae',
                                  'kind': 'paper',
                                  'date': '4 DIC 2026',
                                  'headline': 'El presidente del Senado pone fecha a la investidura de Feijóo: «Confío que entre el 15-20 '
                                              'de enero»',
                                  'keys': ['15-20', 'enero'],
                                  'image': 'media/2026-12-19_es_funciones_fotos/congreso.jpg',
                                  'credit': 'Foto: Barcex, CC BY-SA 3.0'}}]},
             {'id': 'q',
              'place': '¿Y tú qué crees?',
              'cam': [-3.7, 40.0, 2200],
              'drift': [3, 1, 0.9],
              'lines': [{'text': '¿Debería haber un plazo máximo para estar en funciones? Te leo en comentarios.',
                         'keys': ['plazo', 'máximo', 'comentarios.']}]}],
 'post': '¿Por qué Sánchez sigue siendo presidente si perdió las elecciones? 🇪🇸\n'
         '🗳️ El 29N ganó el PP, que con Vox suma mayoría absoluta\n'
         '🏛️ Hasta que haya nuevo presidente, el Gobierno sigue «en funciones»\n'
         '✅ Puede: gestionar el día a día\n'
         '❌ No puede: aprobar presupuestos ni enviar leyes nuevas (Ley del Gobierno, art. 21)\n'
         '📅 23 de diciembre: nuevas Cortes. Investidura de Feijóo, prevista para mediados de enero\n'
         '¿Debería haber un plazo máximo para estar en funciones? 👇\n'
         'Fuentes: Ley 50/1997, BOE, Infobae. Fotos: Wikimedia Commons (créditos en el vídeo).\n'
         '#españa #politica #gobierno #feijoo #sanchez #explicado'}
