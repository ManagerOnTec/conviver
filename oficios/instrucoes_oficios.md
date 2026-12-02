# Ofícios — instruções

## Fluxo de negócio
- A listagem filtra e pagina ofícios do estabelecimento selecionado.
- Cadastro e edição mantêm o texto, anexo e geração de PDF, com assinatura quando habilitada.
- Um ofício pode estar ligado a um acordo de faturamento; a listagem oferece impressão e abertura de e-mail, mesmo quando não há anexo próprio.

## Regras obrigatórias (invariantes)
- Preservar vínculo com acordo, destinatários e conteúdo do `mailto` para ofícios vinculados; nos demais, montar o e-mail com observação e texto do ofício.
- Manter filtros e paginação na sessão, além dos rótulos e destinos das ações da listagem.
- Não alterar auditoria, estabelecimento ou geração/assinatura de PDF.

## Menu e telas
- `oficios_listar`, `oficios_cadastrar`, `oficios_editar` e `oficios_excluir`.

## Validações
- Manter validação do texto e dos formatos de anexo existentes.

## Não fazer
- Não mudar views, forms, modelos ou JavaScript para ajustes de CSS/HTML.
- Não remover ações de edição, exclusão, anexo, e-mail ou impressão.

## Como testar
- Conferir filtros, paginação, ícones/ações, anexo e abertura de e-mail sem alterar URLs ou parâmetros.
- Executar `python manage.py check`.
