"""Modelos do Gerador de Relatórios (tela própria no cadindex — sem Admin).

Tudo é SELECIONÁVEL: app/modelo de origem, campos, campo da FK a exibir,
operador de filtro, exclusões e aparência. O usuário nunca digita JSON — a
configuração é montada por selects/checkboxes no montador
(``views.py`` + ``templates/gerador_relatorios/montar.html``).
"""
from django.contrib.auth.models import User
from django.db import models


class RelatorioPersonalizado(models.Model):
    """Configuração de um relatório gerado sob demanda em PDF."""

    nome = models.CharField('Nome', max_length=120, unique=True)
    modelo_app = models.CharField('Módulo', max_length=100)
    modelo_nome = models.CharField('Modelo', max_length=100)

    # ---- aparência --------------------------------------------------------
    titulo = models.CharField('Título do relatório', max_length=200, default='')
    orientacao = models.CharField(
        'Orientação', max_length=1,
        choices=(('R', 'Retrato'), ('P', 'Paisagem')), default='R')
    logo = models.ImageField(
        'Logo (canto esquerdo do cabeçalho)', upload_to='gerador_relatorios/',
        blank=True, null=True)
    imagem = models.ImageField(
        'Imagem adicional', upload_to='gerador_relatorios/',
        blank=True, null=True)
    imagem_posicao = models.CharField(
        'Posição da imagem adicional', max_length=1, choices=(
            ('C', 'Cabeçalho (à direita do título)'),
            ('B', 'Corpo (acima da tabela)'),
            ('F', 'Rodapé (à direita)')),
        default='C')
    rodape_esquerda = models.CharField(
        'Rodapé — esquerda', max_length=200, blank=True, default='')
    rodape_centro = models.CharField(
        'Rodapé — centro', max_length=200, blank=True, default='')
    rodape_direita = models.CharField(
        'Rodapé — direita', max_length=200, blank=True, default='')

    # ---- auditoria --------------------------------------------------------
    us_registro = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='+', verbose_name='Registrado por')
    dt_registro = models.DateTimeField('Registrado em', auto_now_add=True)
    us_atualizacao = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='+', verbose_name='Atualizado por')
    dt_atualizacao = models.DateTimeField(
        'Atualizado em', auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = 'Relatório personalizado'
        verbose_name_plural = '1. Relatórios personalizados'

    def __str__(self):
        return self.nome

    @property
    def modelo(self):
        from django.apps import apps
        return apps.get_model(self.modelo_app, self.modelo_nome)

    @property
    def orientacao_paisagem(self):
        return self.orientacao == 'P'


class RelatorioCampo(models.Model):
    """Coluna do relatório. FKs mostram o CAMPO da FK selecionado."""

    relatorio = models.ForeignKey(
        RelatorioPersonalizado, on_delete=models.CASCADE,
        related_name='campos_rel')
    campo = models.CharField('Campo do modelo', max_length=100)
    rotulo = models.CharField('Rótulo da coluna', max_length=120)
    fk_campo = models.CharField(
        'Campo da FK a exibir', max_length=100, blank=True, default='',
        help_text='Vazio = campo simples; pk/__str__/nome de campo quando FK.')
    ordem = models.PositiveSmallIntegerField('Ordem', default=0)
    totalizar = models.BooleanField('Totalizar coluna', default=False)

    class Meta:
        ordering = ('ordem', 'pk')
        verbose_name = 'Campo do relatório'
        verbose_name_plural = '2. Campos do relatório'

    def __str__(self):
        return f'{self.rotulo} ({self.campo})'


class RelatorioFiltro(models.Model):
    """Filtro: campo + operador SELECIONADO + valor (data/número/texto)."""

    relatorio = models.ForeignKey(
        RelatorioPersonalizado, on_delete=models.CASCADE,
        related_name='filtros_rel')
    campo = models.CharField('Campo', max_length=100)
    operador = models.CharField('Operador', max_length=10, choices=(
        ('=', 'Igual a'),
        ('!=', 'Diferente de'),
        ('<', 'Menor que'),
        ('<=', 'Menor ou igual'),
        ('>', 'Maior que'),
        ('>=', 'Maior ou igual'),
        ('contem', 'Contém (texto)'),
    ), default='=')
    valor = models.CharField('Valor', max_length=200, blank=True, default='')

    class Meta:
        verbose_name = 'Filtro do relatório'
        verbose_name_plural = '3. Filtros do relatório'

    def __str__(self):
        return f'{self.campo} {self.operador} {self.valor}'


class RelatorioOperacao(models.Model):
    """Coluna calculada: fórmula aritmética com nomes de campos."""

    relatorio = models.ForeignKey(
        RelatorioPersonalizado, on_delete=models.CASCADE,
        related_name='operacoes_rel')
    nome = models.CharField('Nome da coluna', max_length=60)
    rotulo = models.CharField('Rótulo', max_length=120, blank=True, default='')
    formula = models.CharField('Fórmula', max_length=200)
    totalizar = models.BooleanField('Totalizar coluna', default=False)
    ordem = models.PositiveSmallIntegerField('Ordem', default=0)

    class Meta:
        ordering = ('ordem', 'pk')
        verbose_name = 'Operação do relatório'
        verbose_name_plural = '4. Operações do relatório'

    def __str__(self):
        return f'{self.nome} = {self.formula}'


class RelatorioExclusao(models.Model):
    """Exclusão ("não compor"): classe/classificação/faturamento fora."""

    relatorio = models.ForeignKey(
        RelatorioPersonalizado, on_delete=models.CASCADE,
        related_name='exclusoes_rel')
    campo = models.CharField('Campo', max_length=100)
    valor = models.CharField(
        'Valor excluído', max_length=200,
        help_text='pk do item selecionado no montador.')

    class Meta:
        verbose_name = 'Exclusão do relatório'
        verbose_name_plural = '5. Exclusões do relatório'

    def __str__(self):
        return f'{self.campo} ≠ {self.valor}'
