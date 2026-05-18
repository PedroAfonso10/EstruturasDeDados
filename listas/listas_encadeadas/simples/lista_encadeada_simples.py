'''
Listas encadeadas simples (LSE) armazenam elementos em nós conectados por referências. Cada nó contém um valor e uma referência para o próximo nó da sequência. A alocação de memória ocorre dinamicamente à medida que novos nós são inseridos, permitindo que a estrutura cresça ou diminua conforme necessário.
'''
from node import Node 

class ListaEncadeadaSimples:
    def __init__(self):
        self.head = None


    def show_list(self):
        if self.head is None:
            print("Lista Vazia")
            return
        
        current = self.head
        # Percorre todos os nós da lista e imprime o valor de cada nó
        while current is not None:
            print(current.value, end=' -> ')
            current = current.next
        
        print("NONE")


    def insert_start(self, value):
        new = Node(value)

        new.next = self.head # Novo nó aponta para o antigo
        self.head = new # Novo nó se torna o inicio da lista 


    def insert_end(self, value):
        new = Node(value)

        if self.head is None:
            self.head = new
            return
        
        current = self.head
        # Percorre até o último nó 
        while current.next is not None:
            current = current.next

        # Insere o elemento no fim
        current.next = new 
    

    def remove_start(self):
        if self.head is None:
            print("Lista vazia. Sem remoção no inicio por não haver elementos")
            return

        removed = self.head.value
        self.head = self.head.next # O próximo nó se torna o primeiro
        
        print(f"Elemento removido: {removed}")


    def remove_end(self):
        if self.head is None:
            print("Lista vazia. Sem remoção no fim por não haver elementos")
            return

        if self.head.next is None:
            removed = self.head.value
            self.head = None

            print(f"Elemento final removido: {removed}")
            return

        current = self.head
        # Percorre até o penúltimo nó
        while current.next.next is not None:
            current = current.next
        
        removed = current.next.value
        current.next = None

        print(f"Elemento final removido: {removed}")


# Main
lse = ListaEncadeadaSimples()
lse.insert_start(10)
lse.insert_start(8)
lse.insert_end(9)
lse.show_list()
lse.remove_start()
lse.insert_start(7)
lse.insert_end(11)
lse.show_list()
lse.remove_end()
lse.show_list()
lse.remove_start()
lse.show_list()