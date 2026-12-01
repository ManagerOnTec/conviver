# Gestão de Leitos — instruções

## Fluxo de negócio
- O mapa mostra leitos e ocupações do estabelecimento selecionado.
- Usuários autorizados podem ocupar, transferir, atualizar situação, registrar saída e consultar o histórico.

## Regras obrigatórias (invariantes)
- A liberação de visualizar, editar e excluir continua sendo controlada por `ParametrosGestaoLeitos.pode()`.
- Filtros e paginação preservam a consulta; movimentos e histórico não são alterados por ajustes visuais.
- Mensagens de acesso negado e validação permanecem visíveis.

## Menu e telas
- Mapa de leitos, mapa visual, cadastro/edição/detalhe de ocupação e ações de leito.

## Validações
- Não alterar validações de ocupação, transferência, saída, situação ou estabelecimento.

## Não fazer
- Não mudar views, forms, modelos ou JavaScript para ajustes de CSS/HTML.
- Não exibir ações que o usuário não está autorizado a executar.

## Como testar
- Conferir mapa e filtros; testar visualização, ocupação e ações conforme as permissões do usuário.
- Executar `python manage.py check`.
