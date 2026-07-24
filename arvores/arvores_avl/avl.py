"""
Árvores AVL são árvores binárias de busca que se mantêm balanceadas automaticamente. Assim como na ABB, os valores menores ficam à 
esquerda do nó e os valores maiores ficam à direita, mas a AVL guarda também a altura de cada subárvore e, após cada inserção ou remoção, 
verifica o fator de balanceamento dos nós, aplicando rotações quando necessário. Essa organização garante que a árvore nunca fique muito 
"torta" para um dos lados, mantendo as operações de busca, inserção e remoção sempre eficientes.
"""

from node import No

class Arvore:
    def __init__(self):
        self.raiz = None

    # MÉTODOS AUXILIARES DA AVL - INICIO 
    def _get_altura(self, no_atual):
        if no_atual is None:
            return 0
        return no_atual.altura

    def _get_fator_balanceamento(self, no_atual):
        if no_atual is None:
            return 0
        return self._get_altura(no_atual.esquerda) - self._get_altura(no_atual.direita)

    def _atualizar_altura(self, no_atual):
        if no_atual is not None:
            no_atual.altura = 1 + max(self._get_altura(no_atual.esquerda), self._get_altura(no_atual.direita))


    # ROTAÇÕES DA AVL 
    def _rotar_direita(self, y):
        x = y.esquerda
        T2 = x.direita

        # Executa a rotação
        x.direita = y
        y.esquerda = T2

        # Atualiza as alturas (a ordem importa: a base muda primeiro)
        self._atualizar_altura(y)
        self._atualizar_altura(x)

        return x

    def _rotar_esquerda(self, x):
        y = x.direita
        T2 = y.esquerda

        # Executa a rotação
        y.esquerda = x
        x.direita = T2

        # Atualiza as alturas
        self._atualizar_altura(x)
        self._atualizar_altura(y)

        return y

    def _rebalancear(self, no_atual):
        if no_atual is None:
            return no_atual

        # Atualiza a altura do nó atual
        self._atualizar_altura(no_atual)
        fb = self._get_fator_balanceamento(no_atual)

        # Caso LL ou LR (Pesado para a Esquerda)
        if fb > 1:
            # Caso LR: Sinais opostos exigem rotação dupla
            if self._get_fator_balanceamento(no_atual.esquerda) < 0:
                no_atual.esquerda = self._rotar_esquerda(no_atual.esquerda)
            return self._rotar_direita(no_atual)

        # Caso RR ou RL (Pesado para a Direita)
        if fb < -1:
            # Caso RL: Sinais opostos exigem rotação dupla
            if self._get_fator_balanceamento(no_atual.direita) > 0:
                no_atual.direita = self._rotar_direita(no_atual.direita)
            return self._rotar_esquerda(no_atual)

        return no_atual
    # MÉTODOS AUXILIARES DA AVL - FIM 


    # METODOS JÁ EXISTENTES 
    # Alterado 
    def inserir_no(self, valor):
        # AVL: Alterado para receber o nó atualizado (caso a raiz mude por rotação)
        self.raiz = self._inserir_recursivo(self.raiz, valor)

    def _inserir_recursivo(self, no_atual, valor):
        if no_atual is None:
            return No(valor)

        if valor < no_atual.valor:
            no_atual.esquerda = self._inserir_recursivo(no_atual.esquerda, valor)
        elif valor > no_atual.valor:
            no_atual.direita = self._inserir_recursivo(no_atual.direita, valor)
        else:
            return no_atual  # Elementos duplicados ignorados

        # AVL: Retorna o nó após passar pela verificação de balanceamento
        return self._rebalancear(no_atual)


    # Inalterado 
    def buscar_no(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, no_atual, valor):
        if no_atual is None or no_atual.valor == valor:
            return no_atual
        
        if valor < no_atual.valor:
            return self._buscar_recursivo(no_atual.esquerda, valor)
        return self._buscar_recursivo(no_atual.direita, valor)
    
    # Inalterado
    def remover_no(self, valor):
        self.raiz = self._remover_recursivo(self.raiz, valor)

    # Alterado
    def _remover_recursivo(self, no_atual, valor):
        if no_atual is None:
            return no_atual

        if valor < no_atual.valor:
            no_atual.esquerda = self._remover_recursivo(no_atual.esquerda, valor)
        elif valor > no_atual.valor:
            no_atual.direita = self._remover_recursivo(no_atual.direita, valor)
        else:
            # Encontrou o nó a ser removido
            # Caso 1 e 2: Um filho ou Folha
            if no_atual.esquerda is None:
                return no_atual.direita
            elif no_atual.direita is None:
                return no_atual.esquerda

            # Caso 3: Dois filhos
            sucessor = self._encontrar_minimo(no_atual.direita)
            no_atual.valor = sucessor.valor
            no_atual.direita = self._remover_recursivo(no_atual.direita, sucessor.valor)

        #AVL:
        # Se após a remoção a subárvore ficou vazia
        if no_atual is None:
            return no_atual

        # Retorna o nó atualizado após passar pelo rebalanceamento
        return self._rebalancear(no_atual)
    
    # Inalterado
    def _encontrar_minimo(self, no_atual):
        while no_atual.esquerda is not None:
            no_atual = no_atual.esquerda
        return no_atual


    # Inalterado
    def mostrar_arvore(self):
        elementos = []
        self._em_ordem_recursivo(self.raiz, elementos)
        print("Árvore AVL (Em-Ordem):", elementos)

    # Inalterado
    def _em_ordem_recursivo(self, no_atual, elementos):
        if no_atual is not None:
            self._em_ordem_recursivo(no_atual.esquerda, elementos)
            # Modificado temporariamente para ver a altura guardada em cada nó
            elementos.append(f"{no_atual.valor}(h:{no_atual.altura})")
            self._em_ordem_recursivo(no_atual.direita, elementos)


# PROGRAMA PRINCIPAL
arvore1 = Arvore()
arvore1.inserir_no(30)
arvore1.inserir_no(20)
arvore1.inserir_no(10)
arvore1.inserir_no(40)
arvore1.inserir_no(50)
arvore1.inserir_no(25)
arvore1.mostrar_arvore()