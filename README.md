# Sistema de Gestão de Biblioteca (POO)

Projeto desenvolvido em Python para praticar conceitos de Programação Orientada a Objetos. O sistema cria bibliotecas, registra livros e revistas, aplica descontos por tipo de item e permite gerenciar avaliações.

## Funcionalidades

- Criação de bibliotecas;
- Cadastro de livros e revistas em uma biblioteca;
- Aplicação de desconto específico para cada item:
  - Livro: 10%;
  - Revista: 5%;
- Exibição formatada dos itens cadastrados;
- Alteração do estado da biblioteca entre ativada e desativada;
- Registro de avaliações por cliente;
- Cálculo da média das avaliações;
- Listagem das bibliotecas cadastradas.

## Estrutura do projeto

```text
Gest_Biblioteca_OOP/
├── app.py
├── README.md
└── modelos/
    ├── avaliacao.py
    ├── biblioteca.py
    └── itens/
        ├── item_biblioteca.py
        ├── livro.py
        └── revista.py
```

## Descrição das classes

### `ItemBiblioteca`

Classe abstrata base para itens da biblioteca. Define os atributos comuns:

- `titulo`;
- `autor`;
- `preco`.

Também declara o método abstrato `aplicar_desconto()`, que deve ser implementado pelas classes filhas.

### `Livro`

Herda de `ItemBiblioteca` e representa um livro. Possui o atributo adicional:

- `isbn`.

O método `aplicar_desconto()` reduz o preço em 10%.

### `Revista`

Herda de `ItemBiblioteca` e representa uma revista. Possui o atributo adicional:

- `edicao`.

O método `aplicar_desconto()` reduz o preço em 5%.

### `Biblioteca`

Gerencia uma biblioteca e seus itens. Responsável por:

- manter a coleção de itens;
- controlar o estado ativo ou desativado;
- receber avaliações;
- calcular a média das avaliações;
- exibir os itens cadastrados;
- listar todas as bibliotecas criadas por meio de um método de classe.

### `Avaliacao`

Representa a avaliação feita por um cliente. Contém:

- nome do cliente;
- nota atribuída.

## Conceitos de POO utilizados

- Abstração;
- Encapsulamento;
- Herança;
- Polimorfismo;
- Classes abstratas;
- Métodos de classe;
- Métodos de instância;
- Propriedades;
- Composição;
- Uso de `isinstance()` para validação de tipos.

## Pré-requisitos

- Python 3 instalado;
- Não há dependências externas.

## Como executar

1. Abra o terminal na pasta raiz do projeto.

2. Execute:

```powershell
python app.py
```

A aplicação cria duas bibliotecas, adiciona dois livros e uma revista à biblioteca da cidade, aplica os descontos e exibe os dados dos itens.

## Exemplo de uso

```python
from modelos.biblioteca import Biblioteca
from modelos.itens.livro import Livro

biblioteca = Biblioteca("Biblioteca Central")
livro = Livro("Python para iniciantes", "Maria Silva", 100.0, "978-1234567890")

livro.aplicar_desconto()
biblioteca.adicionar_item(livro)
biblioteca.exibir_itens()

biblioteca.alterna_estado()
biblioteca.receber_avaliacao("João", 9)
biblioteca.receber_avaliacao("Ana", 8)

print(biblioteca.ativo)
print(biblioteca.media_avaliacoes)
```

Depois de executado, o método `exibir_itens()` apresenta os dados do item com o preço já descontado.

## Possíveis melhorias

- Criar uma interface de menu no terminal;
- Permitir remover itens;
- Validar os dados inseridos pelo usuário;
- Permitir pesquisar livros por título, autor ou ISBN;
- Persistir os dados em arquivos ou banco de dados;
- Adicionar testes automatizados;
- Transformar o projeto em uma API ou aplicação gráfica;
- Melhorar a validação das notas das avaliações.

## Objetivo educacional

Este projeto foi criado como exercício prático de Python para demonstrar a organização de um sistema em classes e a reutilização de código por meio de herança e abstração.
