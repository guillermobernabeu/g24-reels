# Guion G24 — Tanda España · «¿Quién manda ahora en el PSOE?» (VARIANTE CON FOTOS de 2026-12-16_es_psoe; misma voz, pieza extra, 16-12-2026 a las 13:00)
# Fuentes (consultadas el 12-12-2026):
#  Infobae, 30-11: Sánchez dimite como secretario general del PSOE y no recogerá su acta; «Desde hoy soy un militante más» (El Debate)
#  El Independiente, 06-12: el PSOE se reagrupa en torno a Armengol (presidenta de la gestora) y se da hasta fin de año para decidir la fecha del congreso
#  El Boletín: gana fuerza aplazar las primarias hasta después de mayo (elecciones municipales y autonómicas)
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-16_es_psoe/creditos.txt

GUION = {'name': '2026-12-20_es_psoe_fotos',
 'hora': '13:00',
 'cover_text': ['¿QUIÉN MANDA', 'EN EL PSOE', 'AHORA?'],
 'tempo': 1.1,
 'hook': {'cam': [-3.7, 40.2, 1500],
          'drift': [-4, 1, 1.2],
          'countries': ['es'],
          'lines': [{'text': 'El PSOE se ha quedado sin líder. ¿Quién manda ahora?', 'keys': ['sin', 'líder.']}]},
 'stories': [{'id': 'dim',
              'place': 'Ferraz · Madrid',
              'cam': [-3.72, 40.43, 700],
              'countries': ['es'],
              'pins': [{'lon': -3.716, 'lat': 40.428, 'label': 'FERRAZ', 'sub': 'Sede del PSOE', 'at': 0.5}],
              'lines': [{'text': 'Tras perder las elecciones, Sánchez dimitió como líder del partido y renunció a su escaño.',
                         'keys': ['dimitió', 'escaño.'],
                         'card': {'type': 'news',
                                  'outlet': 'Infobae',
                                  'kind': 'paper',
                                  'date': '30 NOV 2026',
                                  'headline': 'Pedro Sánchez dimite: deja la secretaría general del PSOE y no recogerá su acta de diputado',
                                  'keys': ['dimite', 'acta'],
                                  'image': 'media/2026-12-16_es_psoe/ferraz.jpg',
                                  'credit': 'Sede del PSOE, calle Ferraz. Foto: Wikimedia Commons'}}],
              'quotes': [{'text': 'Desde hoy soy un militante más',
                          'who': 'Pedro Sánchez, 30 de noviembre',
                          'at': {'line': 'dim1', 'off': 1.2},
                          'y': 1180}]},
             {'id': 'ges',
              'place': 'La gestora',
              'cam': [-3.7, 40.42, 900],
              'countries': ['es'],
              'lines': [{'text': 'Ahora manda una gestora: un equipo provisional que dirige el partido hasta elegir nuevo líder.',
                         'keys': ['gestora:', 'provisional'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-20_es_psoe_fotos/ferraz.jpg',
                                  'credit': 'Foto: Luis García (Zaqarbal), CC BY-SA 3.0',
                                  'label': 'FERRAZ, SEDE DEL PSOE'}},
                        {'text': 'La preside Francina Armengol, que ha sido presidenta del Congreso.',
                         'keys': ['Armengol,', 'Congreso.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-20_es_psoe_fotos/armengol.jpg',
                                  'credit': 'Foto: Govern de les Illes Balears, CC BY-SA 2.5',
                                  'label': 'FRANCINA ARMENGOL'}}]},
             {'id': 'cuando',
              'place': '¿Y el nuevo líder?',
              'cam': [-3.7, 40.0, 1700],
              'countries': ['es'],
              'lines': [{'text': '¿Y cuándo habrá nuevo líder? Aún no hay fecha.', 'keys': ['nuevo', 'líder?', 'fecha.']},
                        {'text': 'Y gana fuerza esperar hasta después de las elecciones de mayo.', 'keys': ['después', 'mayo.']}]},
             {'id': 'q',
              'place': '¿Y tú qué crees?',
              'cam': [-3.7, 40.0, 2200],
              'drift': [3, 1, 0.9],
              'lines': [{'text': '¿Quién debería liderar ahora el PSOE? Te leo en comentarios.', 'keys': ['liderar', 'comentarios.']}]}],
 'post': '¿Quién manda ahora en el PSOE? 🌹\n'
         '🇪🇸 Tras perder el 29N, Sánchez dimitió como secretario general y no recogió su escaño: «Desde hoy soy un militante más»\n'
         '🏛️ Ahora dirige una gestora, un equipo provisional presidido por Francina Armengol\n'
         '📅 Sin fecha para elegir nuevo líder; gana fuerza esperar a después de las elecciones de mayo\n'
         '¿Quién debería liderar ahora el PSOE? 👇\n'
         'Fuentes: Infobae, El Debate, El Independiente, El Boletín. Fotos: Wikimedia Commons (créditos en el vídeo).\n'
         '#españa #politica #psoe #sanchez #noticias #explicado'}
