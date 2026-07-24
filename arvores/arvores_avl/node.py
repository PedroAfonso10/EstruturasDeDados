""""
Um nó é uma estrutura que armazena um valor, referências para os próximos nós da hierarquia (esquerda e direita) e a altura da subárvore 
que tem esse nó como raiz. Quando um nó não possui filhos, essas referências apontam para None, indicando o fim daquele ramo da árvore, 
e sua altura começa em 1, já que todo nó novo é criado como uma folha. Essa informação de altura é o ajuste que diferencia o nó da AVL do 
nó da ABB, pois é através dela que a árvore calcula o fator de balanceamento de cada nó e decide quando precisa se reorganizar por meio de 
rotações.
"""

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.altura = 1  # Ajuste AVL: Todo nó novo começa com altura 1