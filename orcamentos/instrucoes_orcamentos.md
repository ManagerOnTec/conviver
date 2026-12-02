# Orçamentos — instruções

## Fluxo de negócio
- A listagem filtra e pagina orçamentos do estabelecimento selecionado.
- Cadastro e edição mantêm observação, texto do orçamento, anexo e geração de PDF, com assinatura quando habilitada.
- A listagem oferece edição, exclusão, visualização de anexo, e-mail com observação e texto do orçamento (mesmo sem anexo próprio) e impressão do PDF ativo.

## Regras obrigatórias (invariantes)
- Preservar filtros, paginação, estado do orçamento e destinos das ações da listagem.
- Não alterar auditoria, estabelecimento ou geração/assinatura de PDF em mudanças visuais.

## Menu e telas
- `orcamentos_listar`, `orcamentos_cadastrar`, `orcamentos_editar` e `orcamentos_excluir`.

## Validações
- Manter validação do texto e dos formatos de anexo existentes.

## Não fazer
- Não mudar views, forms, modelos ou JavaScript para ajustes de CSS/HTML.
- Não remover ações de edição, exclusão, anexo, e-mail ou impressão.

## Como testar
- Conferir filtros, paginação, ícones/ações, anexo e PDF sem alterar URLs ou parâmetros.
- Executar `python manage.py check`.
