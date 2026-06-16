'''
Árvores são estruturas de dados não lineares organizadas de forma hierárquica. Em uma árvore binária de busca (ABB), os valores menores ficam à esquerda do nó, enquanto os valores maiores ficam à direita. Essa organização permite operações de busca, inserção e remoção mais eficientes.
'''
from node import Node

class ArvoreBinariaDeBusca:
    def __init__(self):
        self.raiz = None


    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = Node(valor)
        else:
            self._inserir_recursivo(valor, self.raiz)


    def _inserir_recursivo(self, valor, no):
        if valor >= no.valor:
            if no.direita is None:
                no.direita = Node(valor)
            else:
                self._inserir_recursivo(valor,no.direita)
        #menor (a esquerda)
        else:
            if no.esquerda is None:
                no.esquerda = Node(valor)
            else:
                self._inserir_recursivo(valor,no.esquerda)


    def mostrar_em_ordem(self):
        if self.raiz is None:
            print("Arvore vazia!")
        else:
            self._mostrar_em_ordem_recursivo(self.raiz)


    def _mostrar_em_ordem_recursivo(self, no):
        if no is not None:
            self._mostrar_em_ordem_recursivo(no.esquerda)
            print(no.valor)
            self._mostrar_em_ordem_recursivo(no.direita)


    def remover(self, valor):
        if self.raiz != None:
            self.raiz = self._remover_recursivo(valor, self.raiz)


    def _remover_recursivo(self, valor, no):
        if no is None:
            return None
        #ALVO
        if no.valor == valor:
            #APAGAR
            #FOLHA
            if (no.direita is None and no.esquerda is None):
                return None
            #SO FILHO ESQUERDA
            elif (no.direita is None):
                return no.esquerda
            #SO FILHO DIREITA
            elif (no.esquerda is None):
                return no.direita

            #DOIS FILHOS
            #menor dos maiores
            substituto = self._menor_elemento(no.direita)
            no.valor = substituto.valor
            no.direita = self._remover_recursivo(no.valor, no.direita)
        else:
            if valor < no.valor:
                no.esquerda = self._remover_recursivo(valor, no.esquerda)
            else:
                no.direita = self._remover_recursivo(valor, no.direita)
        return no


    def _menor_elemento(self, no):
        if no is None:
            return None
        else:
            if no.esquerda is None:
                return no
            else:
                return self._menor_elemento(no.esquerda)


    def calcular_altura(self):
        if self.raiz is None:
            print("ÁRVORE VAZIA")
        else:
            altura = self._calcular_altura_recursivo(self.raiz)
            print(f"Altura: {altura}")


    def _calcular_altura_recursivo(self, no):
        if no is None:
            return 0
        
        altura_esquerda = self._calcular_altura_recursivo(no.esquerda)
        altura_direita = self._calcular_altura_recursivo(no.direita)

        return max(altura_esquerda, altura_direita) + 1


    def buscar(self, valor):
        if self.raiz is None:
            print("ÁRVORE VAZIA")
        else:
            alvo = self._buscar_recursivo(valor, self.raiz)
            if alvo is not None:
                print(f"Valor encontrado: {alvo.valor}")
            else:
                print(f"Valor {valor} não encontrado")


    def _buscar_recursivo(self, valor, no):
        if no is None:
            return None
        
        if no.valor == valor:
            return no

        if valor >= no.valor:
            return self._buscar_recursivo(valor, no.direita)

        return self._buscar_recursivo(valor, no.esquerda)

# MAIN
arvore1 = ArvoreBinariaDeBusca()
arvore1.inserir(40)
arvore1.inserir(26)
arvore1.inserir(80)
arvore1.inserir(28)
arvore1.inserir(43)
arvore1.inserir(15)
arvore1.mostrar_em_ordem()
arvore1.buscar(40)
arvore1.remover(40)
print('APOS EXCLUSAO:')
arvore1.mostrar_em_ordem()
arvore1.calcular_altura()
arvore1.buscar(43)
arvore1.buscar(40)