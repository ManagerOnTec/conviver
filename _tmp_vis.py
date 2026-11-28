"""Verificação (rollback): mapa visual renderiza e botão abre a tela."""
import os

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'managerontec.settings')
django.setup()

from django.db import transaction
from django.test import Client
from django.contrib.auth.models import User

with transaction.atomic():
    from admin_cadastros.models import Estabelecimento
    user = User.objects.filter(is_superuser=True).first()
    est = Estabelecimento.objects.first()
    client = Client(SERVER_NAME='localhost')
    client.force_login(user)
    s = client.session
    s['estabelecimento_id'] = est.pk
    s.save()

    r = client.get('/leitos/leito_visual/')
    html = r.content.decode()
    resultados = {
        'status_200': r.status_code == 200,
        'board': 'glv-board' in html,
        'salvar': 'glv-btn-salvar' in html,
        'js_drag': 'dragstart' in html,
        'url_salvar': '/leitos/leito_visual_salvar/' in html,
        'zoom_bar': 'glv-zoom-bar' in html,
        'badge_pend': 'glv-badge-pend' in html,
        'beforeunload': 'beforeunload' in html,
    }
    print('RESULTADOS:', resultados)
    assert all(resultados.values())
    print('mapa visual refinado ✓')
    raise RuntimeError('rollback')
