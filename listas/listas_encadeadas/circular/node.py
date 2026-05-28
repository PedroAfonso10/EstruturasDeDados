'''
Um nó é uma estrutura que armazena um valor e referências para o próximo e o nó anterior da sequência. Em listas duplamente encadeadas circulares, o último nó aponta para o primeiro, e o primeiro aponta para o último.
'''

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None