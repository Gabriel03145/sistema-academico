Markdown

# Sistema de gerenciamento acadêmico

Este é um sistema de gerenciamento acadêmico modular executado via terminal desenvolvido para o gerenciamento de notas e acompanhamento de desempenho acadêmico dos estudantes. A aplicação automatiza o processo de cálculo de médias e gera relatórios a partir de dados armazenados.

---

# Funcionalidades

* Centraliza dados, organizando os registros através de uma lista de dicionários contendo dados brutos dos estudantes (nome e notas).
* Processa médias aritméticas com arredondamento de precisão (duas casas decimais) e tratamento para listas vazias.
* Exibe uma tabela organizada, alinhada e nítida no terminal para a leitura da gestão escolar.

# Estrutura de arquivos do projeto

Foi divido em módulos para as boas práticas na programação e os padrões de PEP8:
banco_dados: armazena o nome, situação (reprovado ou aprovado) e a lista de notas dos alunos.
operacoes: contém funções 'calcular_media', 'verificar_aprovacao' e a 'gerar_relatorio'que une os dados e a lógica.

# Executar o projeto

Para rodar o sistema e visualizar o relatório acadêmico na sua máquina, siga os passos:
1 Pré-requisitos: tenha Python 3 instalado no computador.
2 Navegação: abra o terminal (ou Prompt de comando) e entre na pasta onde os arquivos estão salvos:
```bash
cd /caminho/da/pasta/do/seu/projeto