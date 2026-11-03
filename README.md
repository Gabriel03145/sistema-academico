# Sistema de Gerenciamento Acadêmico

Programa de terminal em Python que calcula a média de cada aluno, diz se foi aprovado ou reprovado e imprime um relatório alinhado em colunas.

Fiz este projeto para praticar funções, listas de dicionários, separação em módulos e testes com `unittest`.

## O que faz

- Calcula a média das notas e arredonda para 2 casas. Lista de notas vazia dá 0.0, sem erro de divisão por zero.
- Define a situação: aprovado com média 7.0 ou mais, reprovado abaixo disso. A nota de corte pode ser trocada.
- Imprime o relatório com nome, média e situação de cada aluno.
- Avisa quando não há nenhum aluno cadastrado.

## Estrutura

- `dados.py`: lista de alunos de exemplo (nome e notas)
- `gerenciador_notas.py`: `calcular_media`, `verificar_aprovacao` e `gerar_relatorio`
- `test.notas.py`: testes unitários

## Como rodar

Precisa de Python 3. Não há dependências externas.

Gerar o relatório com os alunos de exemplo:

```
python -c "from gerenciador_notas import gerar_relatorio; from dados import banco_estudantes; gerar_relatorio(banco_estudantes)"
```

Rodar os testes:

```
python test.notas.py
```

São 7 testes: média normal, lista vazia, notas zeradas, aprovação, nota exatamente no corte, reprovação e nota de corte igual a zero.

## Limitações

- Os alunos ficam fixos em `dados.py`. Não dá para cadastrar nem salvar nada.
- Não existe menu: o relatório é chamado pelo comando acima.
- Só `calcular_media` e `verificar_aprovacao` têm teste. O `gerar_relatorio` não.
- O arquivo de teste tem o nome `test.notas.py`, então o `python -m unittest discover` não o encontra.

## Próximos passos

- Renomear o teste para `test_notas.py`
- Criar um `main.py` com menu para cadastrar alunos e notas
- Guardar os dados em arquivo ou banco
