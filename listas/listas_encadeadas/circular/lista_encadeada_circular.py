'''
Listas duplamente encadeadas circulares (LDEC) armazenam elementos em nós conectados por referências. Cada nó contém um valor e
referências para o próximo e o nó anterior da sequência. Em listas circulares, o último nó aponta para o primeiro, e o primeiro 
aponta para o último. A alocação de memória ocorre dinamicamente à medida que novos nós são inseridos, permitindo que a 
estrutura cresça ou diminua conforme necessário.
'''
from node import Node

class ListaDuplamenteEncadeadaCircular:
    def __init__(self):
        self.head = None
        self.tail = None


    def show_list(self):
        if self.head is None:
            print("Lista vazia")
            return

        current = self.head

        while True:
            print(current.value, end=" <-> ")

            current = current.next

            # Verifica se retornou ao início da lista
            if current == self.head:
                break

        print("(HEAD)")


    def insert_start(self, value):
        new = Node(value)

        if self.head is None:
            new.next = new
            new.prev = new

            self.head = new
            self.tail = new
            return

        new.next = self.head
        new.prev = self.tail

        self.head.prev = new
        self.tail.next = new

        self.head = new


    def insert_end(self, value):
        new = Node(value)

        # Lista vazia
        if self.head is None:
            new.next = new
            new.prev = new

            self.head = new
            self.tail = new
            return

        new.prev = self.tail
        new.next = self.head

        self.tail.next = new
        self.head.prev = new

        self.tail = new


    def remove_start(self):
        if self.head is None:
            print("Lista vazia")
            return

        if self.head == self.tail:
            removed = self.head.value
            self.head = None
            self.tail = None

            print(f"Elemento removido do início: {removed}")
            return

        removed = self.head.value
        self.head = self.head.next
        self.head.prev = self.tail
        self.tail.next = self.head

        print(f"Elemento removido do início: {removed}")


    def remove_end(self):
        if self.head is None:
            print("Lista vazia")
            return

        if self.head == self.tail:
            removed = self.tail.value

            self.head = None
            self.tail = None

            print(f"Elemento removido do fim: {removed}")
            return

        removed = self.tail.value

        self.tail = self.tail.prev

        self.tail.next = self.head
        self.head.prev = self.tail

        print(f"Elemento removido do fim: {removed}")


# Main
l = ListaDuplamenteEncadeadaCircular()
l.insert_start(10)
l.insert_end(11)
l.insert_end(7)
l.show_list()
l.insert_start(12)
l.insert_end(8)
l.show_list()
l.remove_start()
l.show_list()
l.remove_end()
l.show_list()
l.remove_start()
l.remove_start()
l.remove_start()
l.show_list()