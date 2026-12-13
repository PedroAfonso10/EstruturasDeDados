# 📚 Estruturas de Dados e Algoritmos

Este repositório reúne implementações em Python de conceitos fundamentais de estruturas de dados e algoritmos de busca e ordenação. O material foi construído durante o segundo período de Ciência da Computação, na disciplina de Estrutura de Dados, com o objetivo de oferecer um conteúdo claro, organizado e prático para revisão e estudo.

O projeto foi organizado para facilitar a leitura, a comparação entre abordagens e o uso como referência durante estudos, revisões e exercícios.

## 🎯 Propósito

- Demonstrar implementações de estruturas de dados lineares e não lineares em Python.
- Reunir exemplos clássicos de algoritmos de busca e ordenação.
- Servir como material de apoio para aprendizagem, revisão e prática.
- Manter uma organização modular por tema para facilitar a navegação.

## 🧩 Conteúdo implementado

### 🔍 Algoritmos de Busca (`algoritmos_de_busca/`)
- **Busca Sequencial** (`buscaSequencial.py`): percorre os elementos um a um até encontrar o valor desejado.
- **Busca Binária Iterativa** (`buscaBinariaIterativa.py`): busca em vetores ordenados usando laço de repetição.
- **Busca Binária Recursiva** (`buscaBinariaRecursiva.py`): busca em vetores ordenados usando recursão.

### 🔄 Algoritmos de Ordenação (`algoritmos_de_ordenacao/`)
- **Bubble Sort** (`bubbleSort.py`): ordenação por trocas adjacentes.
- **Insertion Sort** (`insertionSort.py`): ordenação por inserção.
- **Merge Sort** (`mergeSort.py`): ordenação por intercalação (divisão e conquista).
- **Quick Sort** (`quickSort.py`): ordenação rápida com particionamento.
- **Selection Sort** (`selectionSort.py`): ordenação por seleção do menor elemento.

### 📋 Listas (`listas/`)
- **Lista Estática** (`lista_estatica.py`): implementação baseada em vetor/lista de tamanho fixo.
- **Lista Encadeada Simples** (`listas_encadeadas/simples/`): nós com ponteiro para o próximo elemento.
- **Lista Duplamente Encadeada** (`listas_encadeadas/dupla/`): nós com ponteiros para o próximo elemento e para o anterior.
- **Lista Duplamente Encadeada Circular** (`listas_encadeadas/circular/`): lista duplamente encadeada (`next` e `prev`) em que o último nó aponta de volta para o início.

### 🌳 Árvores (`arvores/`)
- **Árvore Binária de Busca — ABB** (`arvore_binaria_de_busca/`): estrutura hierárquica com valores menores à esquerda e maiores à direita.
- **Árvore AVL** (`arvores_avl/`): árvore binária de busca autobalanceada que utiliza fator de balanceamento e rotações para manter a eficiência das operações.

### #️⃣ Tabela Hash (`tabela_hash/`)
- **Tabela Hash com Encadeamento** (`tabela_hash.py`): implementa `HashTable` utilizando método da divisão simples e tratamento de colisões por encadeamento (*chaining*), com operações de inserção, busca e remoção.

## 📁 Estrutura do repositório

```text
EstruturasDeDados/                           # Repositório raiz
├── README.md                                # Documentação principal do projeto
├── .gitignore                               # Arquivos e pastas ignorados pelo Git
├── algoritmos_de_busca/                     # Implementações de algoritmos de busca
│   ├── buscaBinariaIterativa.py             # Busca binária em abordagem iterativa
│   ├── buscaBinariaRecursiva.py             # Busca binária em abordagem recursiva
│   └── buscaSequencial.py                   # Busca sequencial simples
├── algoritmos_de_ordenacao/                 # Implementações de algoritmos de ordenação
│   ├── bubbleSort.py                        # Ordenação por bolha
│   ├── insertionSort.py                     # Ordenação por inserção
│   ├── mergeSort.py                         # Ordenação por intercalação
│   ├── quickSort.py                         # Ordenação rápida
│   └── selectionSort.py                     # Ordenação por seleção
├── arvores/                                 # Estruturas de dados em árvore
│   ├── arvore_binaria_de_busca/             # Árvore Binária de Busca (ABB)
│   │   ├── abb.py                           # Implementação da ABB
│   │   └── node.py                          # Nó da ABB
│   └── arvores_avl/                         # Árvore AVL (autobalanceada)
│       ├── avl.py                           # Implementação da AVL e rotações
│       └── node.py                          # Nó da AVL (com altura)
├── listas/                                  # Estruturas relacionadas a listas
│   ├── lista_estatica.py                    # Implementação de lista estática
│   └── listas_encadeadas/                   # Subpastas com listas encadeadas
│       ├── simples/                         # Lista encadeada simples
│       │   ├── lista_encadeada_simples.py   # Implementação da lista simples
│       │   └── node.py                      # Nó da lista simples
│       ├── dupla/                           # Lista duplamente encadeada
│       │   ├── lista_duplamente_encadeada.py.py  # Implementação da lista dupla
│       │   └── node.py                      # Nó da lista duplamente encadeada
│       └── circular/                        # Lista encadeada circular
│           ├── lista_encadeada_circular.py  # Implementação da lista circular
│           └── node.py                      # Nó da lista circular
└── tabela_hash/                             # Estrutura de tabela de dispersão
    └── tabela_hash.py                       # Implementação da Tabela Hash com chaining
```

## 📊 Resumo de Complexidades

| Estrutura / Algoritmo | Melhor Caso | Caso Médio | Pior Caso |
| :--- | :---: | :---: | :---: |
| Busca Sequencial | O(1) | O(n) | O(n) |
| Busca Binária (Iterativa / Recursiva) | O(1) | O(log n) | O(log n) |
| Bubble Sort (com flag) | O(n) | O(n²) | O(n²) |
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Selection Sort | O(n²) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) |
| ABB (Busca / Inserção / Remoção) | O(1) / O(log n) | O(log n) | O(n) |
| AVL (Busca / Inserção / Remoção) | O(1) / O(log n) | O(log n) | O(log n) |
| Tabela Hash (Busca / Inserção / Remoção) | O(1) | O(1) | O(n) |

## 🛠️ Tecnologias

- **Python 3** (sem dependências externas; apenas biblioteca padrão).

## ▶️ Como executar

1. Clone ou abra o repositório em seu ambiente local:
   ```bash
   git clone https://github.com/PedroAfonso10/EstruturasDeDados.git
   cd EstruturasDeDados
   ```
2. Execute o arquivo `.py` desejado com o interpretador Python:
   ```bash
   python algoritmos_de_busca/buscaSequencial.py
   ```
   > **Nota:** Para módulos que importam `node.py` localmente (como as listas encadeadas e as árvores), execute o comando dentro da pasta do respectivo módulo, por exemplo:
   ```bash
   cd arvores/arvores_avl
   python avl.py
   ```

## 👤 Autor

**Pedro Afonso** — Estudante de Ciência da Computação na UFAL - Arapiraca

- E-mail: peedrro999@gmail.com
- GitHub: [PedroAfonso10](https://github.com/PedroAfonso10/)
