# Atas — instruções

## Fluxo de negócio
- A listagem mantém filtros na sessão e pagina os registros por estabelecimento.
- Cadastro e edição registram assunto, participantes, tipo, observações, ata e anexo; o fluxo também pode gerar PDF assinado.
- A exclusão é feita pela listagem, com confirmação.

## Regras obrigatórias (invariantes)
- Ajustes visuais preservam campos, filtros, nomes GET, paginação, anexos e ações existentes.
- O estabelecimento vem do contexto do usuário; auditoria e geração de PDF permanecem inalteradas.

## Menu e telas
- `atas_listar`, `atas_cadastrar`, `atas_editar` e `atas_excluir`.

## Validações
- Não alterar validações do texto, assinatura, anexos ou estado do registro em mudanças de apresentação.

## Não fazer
- Não mudar views, forms, modelos ou JavaScript para ajustes de CSS/HTML.
- Não remover ações de anexar, editar, excluir ou imprimir.

## Como testar
- Verificar listagem, filtros e paginação; conferir cadastro/edição e ações de anexar e imprimir.
- Executar `python manage.py check`.
