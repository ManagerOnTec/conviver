"""Formulários do gerador — TUDO SELECIONÁVEL, nada digitado (exceto
título/rodapé/fórmula/nome)."""
from django import forms

from .models import (
    RelatorioCampo, RelatorioExclusao, RelatorioFiltro,
    RelatorioOperacao, RelatorioPersonalizado)
from .services import apps_disponiveis, modelos_disponiveis


class RelatorioForm(forms.ModelForm):
    class Meta:
        model = RelatorioPersonalizado
        fields = ('nome', 'modelo_app', 'modelo_nome', 'titulo', 'orientacao',
                  'rodape_esquerda', 'rodape_centro', 'rodape_direita',
                  'logo', 'imagem', 'imagem_posicao')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Modelos de origem sempre SELECIONÁVEIS (carregados por AJAX ao
        # trocar o módulo); o widget pode ficar com o valor gravado.
        self.fields['modelo_app'].widget = forms.Select(
            choices=[('', 'Selecione o módulo…')] + [
                (app, app) for app in apps_disponiveis()])
        self.fields['modelo_nome'].widget = forms.Select(
            choices=[('', 'Selecione o modelo…')] + [
                (nome, nome)
                for nome in modelos_disponiveis(
                    self.initial.get('modelo_app')
                    or (self.instance.modelo_app if self.instance.pk else ''))])


class CampoForm(forms.ModelForm):
    class Meta:
        model = RelatorioCampo
        fields = ('campo', 'rotulo', 'fk_campo', 'totalizar', 'ordem')


class FiltroForm(forms.ModelForm):
    class Meta:
        model = RelatorioFiltro
        fields = ('campo', 'operador', 'valor')


class OperacaoForm(forms.ModelForm):
    class Meta:
        model = RelatorioOperacao
        fields = ('nome', 'rotulo', 'formula', 'totalizar', 'ordem')


class ExclusaoForm(forms.ModelForm):
    class Meta:
        model = RelatorioExclusao
        fields = ('campo', 'valor')
