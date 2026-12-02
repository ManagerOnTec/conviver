from urllib.parse import parse_qs, urlparse

from django.test import SimpleTestCase

from .models import Orcamentos


class OrcamentosMailtoTests(SimpleTestCase):
    def test_mailto_inclui_texto_do_orcamento(self):
        orcamento = Orcamentos(
            observacao='Proposta & serviços',
            orcamento='<p>Item 1: avaliação.</p><p>Valor &amp; prazo.</p>',
        )

        url = orcamento.mailto_email
        parametros = parse_qs(urlparse(url).query)

        self.assertEqual(urlparse(url).scheme, 'mailto')
        self.assertEqual(parametros['subject'], ['Proposta & serviços'])
        self.assertIn('Item 1: avaliação.\nValor & prazo.',
                      parametros['body'][0])
