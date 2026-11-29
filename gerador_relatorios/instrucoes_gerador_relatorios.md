# Gerador de Relatórios — instruções

## Fluxo de negócio
1. O card **“Gerador de Relatórios”** está no **cadastros_index (cadindex)**
   (`admin_cadastros/templates/cadastros/cadastros_index.html` — card
   `card-gerador-relatorios`, visível para staff). NÃO existe no Admin.
2. `relatorios_listar` (tela própria, `base.html`): cartões/listagem dos
   relatórios + **Novo Relatório**.
3. `relatorio_cadastrar`: o usuário escolhe **MÓDULO** e **MODELO** em
   **SELECTS** (modelo carrega por AJAX em `relatorios/modelos/<app>/`,
   `views.modelos_do_app`) + dados de aparência. Nunca digita.
4. `relatorio_montar` — o MONTADOR (tela própria `relatorio_montar.html`):
   - **Coluna 1**: todos os campos do modelo com **busca**; FK marcada;
   - **Coluna 2**: colunas do relatório — FKs exibem **select com o campo da
     FK** (pk/`__str__`/qualquer campo do modelo relacionado) e checkbox
     **Total**; **Operações aritméticas** com **select dos campos
     numéricos** para inserir na fórmula (Σ) — fórmula `+ - * /` só
     digitada como expressão (avaliada por AST, nunca `eval`);
   - **Coluna 3**: **Filtros** (campo + operador dependente do TIPO do
     campo + valor) e **Exclusões** (“não compor o relatório”) com os
     **VALORES CARREGADOS DO BANCO** em select (classe de pagamento,
     classificação, cliente da fatura — `services._excluiveis` também
     detecta FKs para essas classes em qualquer modelo);
   - **Aparência**: título, orientação (Retrato/Paisagem), rodapé em 3
     colunas (esquerda/centro/direita). Logo e imagem (cabeçalho/corpo/
     rodapé) ficam em `relatorio_editar` (upload).
5. **Gerar PDF** (`relatorio_gerar`, ReportLab/Platypus): tabela zebrada,
   cabeçalho repetido, linha de totais, logo à esquerda, “Página N — data”.
6. A configuração fica em MODELS (não JSON digitado):
   `RelatorioCampo`, `RelatorioFiltro`, `RelatorioOperacao`,
   `RelatorioExclusao` — todos os valores vindos de SELEÇÕES do montador.

## Regras obrigatórias (invariantes)
- **Tela PRÓPRIA no cadindex** — não usar ModelAdmin; login obrigatório
  (`@login_required`); breadcrumb simples `(Início, Gerador de Relatórios)`.
- **TUDO SELECIONÁVEL**: modelo, campos, campo da FK, operador, valores de
  exclusão. O usuário NUNCA digita nome de campo/CNPJ/JSON.
- **Fórmula por AST** (`services._avaliar_formula`) — whitelist `+ - * /`.
  NUNCA `eval`/`exec`.
- Erro na geração → mensagem amigável e volta ao montador; nunca 500.
- Introspecção só expõe apps de `APP_LABELS_PERMITIDOS` (models concretos).
- FK exibida via `annotate(F('fk__campo'))` — nunca N+1.
- Exclusões viram `exclude(campo__pk=valor)` — não compõem relatório nem
  totais.
- Padrão das telas próprias: `base.html`, `{% block menul %}` com botões
  laterais, crispy para formulários, mensagens coloridas (verde/amarelo/
  vermelho), auditoria `us_registro`/`us_atualizacao`.

## Menu e telas
- **Card no cadindex**: `Gerador de Relatórios` → `relatorios_listar`.
- Rotas (`gerador_relatorios/urls.py`, prefixo `/relatorios/`):
  - `relatorios/` — listar;
  - `relatorios/novo/` — cadastrar;
  - `relatorios/<pk>/editar/` — dados básicos + logo/imagem (upload);
  - `relatorios/<pk>/excluir/` — excluir (POST com confirm);
  - `relatorios/<pk>/montar/` — montador visual;
  - `relatorios/<pk>/gerar/` — gera o PDF;
  - `relatorios/modelos/<app>/` — AJAX dos modelos do módulo;
  - `relatorios/<pk>/introspeccao/` — JSON (campos/FKs/numéricos/excluíveis
    com valores do banco) para o JS do montador.

## Validações
- `nome` único; modelos/carps só pelos selects (sideralmente o POST aceita
  qualquer string — validado na execução, que levanta erro amigável);
- fórmula com operador fora da whitelist → erro amigável;
- filtros com valor vazio são ignorados;
- exclusões exigem campo e valor (pk selecionado).

## Não fazer
- Não usar `eval` em fórmulas;
- Não criar ModelAdmin para este módulo (tela própria no cadindex);
- Não pedir para o usuário digitar nomes de campo/modelo/JSON;
- Não gerar saída que não seja PDF;
- Não escrever breadcrumb à mão fora do padrão das telas próprias.

## Como testar
- `manage.py check` sem erros; verificação em transação com rollback.
- Roteiro manual mínimo:
  1. cadindex → card **Gerador de Relatórios**;
  2. Novo Relatório: módulo `admin_pagamentos`, modelo `Pagamento`
     (selecionados via select, modelo carregado por AJAX);
  3. Montar: adicionar `valor` (Total ✓) e `fornecedor` (FK →
     “Representação (nome)”); filtro `valor > 100`;
  4. exclusões: se o modelo tiver classe/classificação, excluir um item
     pelo select e conferir que ele não aparece no PDF;
  5. operação: nome `dobro`, inserir campo `valor` por Σ, fórmula
     `valor * 2`;
  6. **Gerar PDF**: conferir título, colunas, total, rodapé; trocar
     orientação para Paisagem e gerar de novo.
