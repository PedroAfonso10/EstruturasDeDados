'''
Um nó é uma estrutura que armazena um valor e referências para os próximos nós da hierarquia (esquerda e direita). Quando um nó não possui filhos, essas referências apontam para None, indicando o fim daquele ramo da árvore.
'''
class Node:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
