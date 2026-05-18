'''
Listas estáticas sequenciais armazenam elementos em posições contíguas de memória, permitindo acesso rápido por índice. Possuem tamanho máximo definido previamente e apresentam custo elevado para inserções e remoções no início ou no meio da estrutura devido à necessidade de deslocamento dos elementos.
'''

class ListaEstatica:
    def __init__(self, size):
        self.array = [None] * size 
        self.size = len(self.array)
        self.n = 0


    def show_list(self):
        if self.n > 0:
            print(self.array[:self.n])
        else:
            print("Lista Vazia")


    def search(self, value):
        for i in range(self.n):
            if value == self.array[i]:
                print(f"Número {value} encontrado no índice {i}.")
                return
        
        print("Elemento não encontrado ")

    
    def insert_end(self, value): 
        if self.n == self.size:
            print("Capacidade máxima atingida")
            return

        self.array[self.n] = value
        self.n += 1


    def insert_start(self, value):
        if self.n == self.size:
            print("Capacidade máxima atingida")
            return
        
        tmp = self.n - 1
        # Desloca os elementos para a direita para deixar o índice vazio para a inserção do elemento
        while tmp >= 0:
            self.array[tmp + 1] = self.array[tmp]
            tmp -= 1
        
        self.array[0] = value
        self.n += 1


    def remove_element(self, value):
        for i in range(self.n):
            if value == self.array[i]:
                j = i
                # Desloca os elementos para a esquerda após remoção
                while j < self.n - 1:
                    self.array[j] = self.array[j + 1]
                    j += 1
                
                self.array[self.n - 1] = None
                self.n -= 1
                return
        
        print("O número não está no array")


    def empty_list(self):
        for i in range(self.n):
            self.array[i] = None

        self.n = 0
        print("Lista esvaziada")
    
# main
l = ListaEstatica(10)
l.insert_start(2)
l.insert_end(8)
l.insert_start(10)
l.show_list()
l.search(11)
l.remove_element(8)
l.show_list()
l.empty_list()
l.show_list()
