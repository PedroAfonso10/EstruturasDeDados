'''
Listas duplamente encadeadas (LDE) armazenam elementos em nós conectados por referências. Cada nó contém um valor e referências para o próximo e o nó anterior da sequência. A alocação de memória ocorre dinamicamente à medida que novos nós são inseridos, permitindo que a estrutura cresça ou diminua conforme necessário.
'''
from node import Node

class ListaDuplamenteEncadeada:
    def __init__(self):
        self.head = None
        self.tail = None
    

    def show_list(self):
        if self.head is None:
            print("Lista vazia")
            return
        
        current = self.head
        # Percorre todos os nós da lista e imprime o valor de cada nó
        while current is not None:
            print(current.value, end=" <--> ")
            current = current.next
        
        print("NONE")


    def insert_start(self, value):
        new = Node(value)

        if self.head is None:
            self.head = new
            self.tail = new
            return

        new.next = self.head
        self.head.prev = new
        self.head = new  


    def insert_end(self, value):
        new = Node(value)

        if self.head is None:
            self.head = new 
            self.tail = new
            return 
        
        new.prev = self.tail
        self.tail.next = new
        self.tail = new 


    def remove_end(self):
        if self.head is None:
            print("Lista vazia")
            return
        
        if self.head == self.tail:
            removed = self.head.value
            self.head = None
            self.tail = None

            print(f'Elemento removido do final: {removed}')
            return

        removed = self.tail.value
        self.tail = self.tail.prev
        self.tail.next = None

        print(f'Elemento removido do final: {removed}')
    

    def remove_start(self):
        if self.head is None:
            print("Lista vazia")
            return
        
        if self.head == self.tail:
            removed = self.head.value
            self.head = None
            self.tail = None

            print(f'Elemento removido do inicio: {removed}')
            return
        
        removed = self.head.value
        self.head = self.head.next
        self.head.prev = None

        print(f'Elemento removido do inicio: {removed}')


# Main
lde = ListaDuplamenteEncadeada()
lde.show_list()
lde.insert_end(10)
lde.insert_end(20)
lde.insert_end(30)
lde.show_list()
lde.insert_start(5)
lde.insert_start(1)
lde.show_list()
lde.remove_start()
lde.show_list()
lde.remove_end()
lde.show_list()
lde.remove_start()
lde.remove_start()
lde.remove_end()
lde.show_list()
lde.remove_start()
lde.remove_end()
lde.insert_end(100)
lde.show_list()