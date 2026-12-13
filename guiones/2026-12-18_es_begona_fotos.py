# Guion G24 — Tanda España · «Begoña Gómez irá a juicio con jurado» (VARIANTE CON FOTOS de 2026-12-14_es_begona; misma voz, pieza extra, 14-12-2026 a las 13:00)
# Fuentes (consultadas el 12-12-2026):
#  Wikipedia «Caso Begoña Gómez» y prensa: el 21-09-2026 el juez Peinado abre juicio oral con jurado por tráfico de influencias
#   y malversación (software de la cátedra de la Universidad Complutense y uso de su asistente de Moncloa para fines privados).
#   La Fiscalía pidió en octubre la absolución de Begoña Gómez y de su asesora.
#  El Español, 12-12: el juez Ignacio de Torres presidirá el juicio; sin fecha, no antes de 10 meses o un año (fuentes de la Audiencia Provincial de Madrid)
#  Ley Orgánica 5/1995 del Tribunal del Jurado: 9 jurados por sorteo; veredicto de culpabilidad con 7 votos
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-14_es_begona/creditos.txt

GUION = {'name': '2026-12-18_es_begona_fotos',
 'hora': '13:00',
 'cover_text': ['BEGOÑA GÓMEZ', 'A JUICIO', '¿DE QUÉ LA ACUSAN?'],
 'tempo': 1.1,
 'hook': {'cam': [-3.7, 40.42, 1400],
          'drift': [-3, 1, 1.2],
          'countries': ['es'],
          'lines': [{'text': 'La mujer de Pedro Sánchez se sentará ante un jurado popular. ¿De qué la acusan?',
                     'keys': ['jurado', 'popular.']}]},
 'stories': [{'id': 'acu',
              'place': 'Madrid',
              'cam': [-3.73, 40.45, 700],
              'countries': ['es'],
              'pins': [{'lon': -3.73, 'lat': 40.45, 'label': 'UNIVERSIDAD COMPLUTENSE', 'at': 0.5}],
              'lines': [{'text': 'El juez la envió a juicio por tráfico de influencias y malversación.',
                         'keys': ['tráfico', 'influencias', 'malversación.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-18_es_begona_fotos/begona.jpg',
                                  'credit': 'Foto: archivo',
                                  'label': 'BEGOÑA GÓMEZ'}},
                        {'text': 'Las acusaciones dicen que usó a una asesora de Moncloa, pagada con dinero público, para asuntos '
                                 'privados.',
                         'keys': ['asesora', 'dinero', 'público,'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-18_es_begona_fotos/moncloa.jpg',
                                  'credit': 'Foto: Luis García (Zaqarbal), CC BY-SA 3.0 es',
                                  'label': 'LA MONCLOA'}},
                        {'text': 'Y que se aprovechó de su posición con su cátedra en la Universidad Complutense.',
                         'keys': ['cátedra', 'Complutense.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-18_es_begona_fotos/complutense.jpg',
                                  'credit': 'Foto: Wikimedia Commons',
                                  'label': 'UNIVERSIDAD COMPLUTENSE'}}]},
             {'id': 'fis',
              'place': 'Presunción de inocencia',
              'cam': [-3.7, 40.42, 1000],
              'countries': ['es'],
              'lines': [{'text': 'Ojo: la Fiscalía pide que la absuelvan. Y hasta que haya sentencia, es inocente.',
                         'keys': ['Fiscalía', 'absuelvan.', 'inocente.'],
                         'card': {'type': 'stat',
                                  'title': 'Presunción de inocencia',
                                  'rows': [['FISCALÍA', 'Pide la absolución'], ['SENTENCIA', 'Todavía no hay']]}}]},
             {'id': 'jur',
              'place': '¿Qué es un jurado?',
              'cam': [-3.7, 40.42, 800],
              'countries': ['es'],
              'lines': [{'text': '¿Y qué es un jurado? Nueve ciudadanos elegidos por sorteo deciden si es culpable o no.',
                         'caption': '¿Y qué es un jurado? 9 ciudadanos elegidos por sorteo deciden si es culpable o no.',
                         'keys': ['9', 'sorteo', 'culpable'],
                         'card': {'type': 'stat',
                                  'title': 'Así funciona un jurado',
                                  'rows': [['9', 'ciudadanos por sorteo'], ['7', 'votos para condenar']],
                                  'note': 'Ley Orgánica del Tribunal del Jurado'}},
                        {'text': 'Para declararla culpable hacen falta siete votos de nueve.',
                         'caption': 'Para declararla culpable hacen falta 7 votos de 9.',
                         'keys': ['7', '9.'],
                         'card': {'type': 'photo',
                                  'image': 'media/2026-12-18_es_begona_fotos/juicio.jpg',
                                  'credit': 'Foto: archivo',
                                  'label': 'SALA DE JUICIO'}},
                        {'text': 'Lo presidirá el juez Ignacio de Torres. Y aún no hay fecha: podría tardar casi un año.',
                         'keys': ['fecha:', 'año.'],
                         'card': {'type': 'news',
                                  'outlet': 'El Español',
                                  'kind': 'paper',
                                  'date': '12 DIC 2026',
                                  'headline': 'El juez Ignacio de Torres presidirá el juicio a Begoña',
                                  'keys': ['presidirá', 'juicio'],
                                  'image': 'media/2026-12-18_es_begona_fotos/audiencia.jpg',
                                  'credit': 'Foto: archivo'}}]},
             {'id': 'q',
              'place': '¿Y tú qué crees?',
              'cam': [-3.7, 40.0, 2200],
              'drift': [3, 1, 0.9],
              'lines': [{'text': '¿Te gustaría ser jurado en un juicio así? Te leo en comentarios.', 'keys': ['jurado', 'comentarios.']}]}],
 'post': 'Begoña Gómez irá a juicio con jurado popular: ¿de qué la acusan? ⚖️\n'
         '🇪🇸 Tráfico de influencias y malversación (auto de septiembre de 2026)\n'
         '🏛️ Las acusaciones: usar a una asesora de Moncloa para asuntos privados y su cátedra en la Complutense\n'
         '👉 La Fiscalía pide su absolución. Hasta que haya sentencia, es inocente\n'
         '👥 Jurado: 9 ciudadanos por sorteo; hacen falta 7 votos para condenar\n'
         '📅 Sin fecha todavía; lo presidirá el juez Ignacio de Torres\n'
         '¿Te gustaría ser jurado en un juicio así? 👇\n'
         'Fuentes: El Español, auto de apertura de juicio oral, Ley del Jurado. Fotos: Wikimedia Commons (créditos en el vídeo).\n'
         '#españa #politica #begoñagomez #juicio #noticias #explicado'}
