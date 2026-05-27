'''
Um nó é uma estrutura que armazena um valor e uma referência para o próximo e/ou anterior nó da sequência. Quando não existe vizinho, a referência recebe None.
'''

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None