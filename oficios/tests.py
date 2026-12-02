from urllib.parse import parse_qs, urlparse

from django.test import SimpleTestCase

from .models import Oficios


class OficiosMailtoTests(SimpleTestCase):
    def test_mailto_de_oficio_sem_acordo_inclui_texto_do_objeto(self):
        oficio = Oficios(
            observacao='Renovação & aditivo',
            oficio='<p>Solicitamos renovação.</p><p>Prazo &amp; valores.</p>',
        )

        url = oficio.mailto_renovacao
        parametros = parse_qs(urlparse(url).query)

        self.assertEqual(urlparse(url).scheme, 'mailto')
        self.assertEqual(parametros['subject'], ['Renovação & aditivo'])
        self.assertIn('Solicitamos renovação.\nPrazo & valores.',
                      parametros['body'][0])
