'''
Um nó é uma estrutura que armazena um valor e uma referência para o próximo nó da sequência. O último nó aponta para None, indicando o fim da lista.
'''

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None