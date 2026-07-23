"""
Uma tabela hash é uma estrutura que armazena valores distribuídos em posições de um vetor, calculadas a partir de uma função hash aplicada sobre a chave.
Quando duas chaves diferentes calculam a mesma posição, ocorre uma colisão; nesse caso, a posição não guarda um único valor, mas uma lista encadeada onde
todos os valores daquela posição são armazenados lado a lado.
"""

class HashTable:
    def __init__(self, tamanho=10):
        self.tamanho = tamanho
        # Cria um vetor de listas vazias para o encadeamento (chaining)
        self.tabela = [[] for _ in range(tamanho)]

    def _hash_func(self, chave):
        # Método da divisão simples
        return chave % self.tamanho

    def inserir(self, chave):
        indice = self._hash_func(chave)
        if chave not in self.tabela[indice]:  # Evita duplicatas
            self.tabela[indice].append(chave)

    def buscar(self, chave):
        indice = self._hash_func(chave)
        return chave in self.tabela[indice]

    def remover(self, chave):
        indice = self._hash_func(chave)
        if chave in self.tabela[indice]:
            self.tabela[indice].remove(chave)


# Main
# Inicializa a tabela com tamanho 10
ht = HashTable(tamanho=10)
ht.inserir(15)  # Vai para a posição 5 (15 % 10 = 5)
ht.inserir(22)  # Vai para a posição 2 (22 % 10 = 2)
ht.inserir(37)  # Vai para a posição 7 (37 % 10 = 7)

# Provocando uma Colisão
ht.inserir(25)  # Colide na posição 5 (25 % 10 = 5), entra na lista encadeada

# Visualizando a estrutura interna da tabela
for i in range(ht.tamanho):
    print(f"Posição {i}: {ht.tabela[i]}")

print("Buscar o número 25:", ht.buscar(25))  # Deve retornar True
print("Buscar o número 99:", ht.buscar(99))  # Deve retornar False

ht.remover(15)
print("Estrutura da Posição 5 após remover o 15:", ht.tabela[5])