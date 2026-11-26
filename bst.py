# Trabalho de Estruturas de Dados 2 - Unipe
# Prof. Edkallenn (Ed)
# Tema 4: Arvores Binarias de Busca (BST)
# Dupla: Joao Victor Ferreira da Costa e Bruna Edileuza Ferreira Cavalcante


class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


class BST:
    def __init__(self):
        self.raiz = None

    # --- INSERCAO ---
    def inserir(self, valor):
        self.raiz = self._inserir(self.raiz, valor)

    def _inserir(self, no, valor):
        # Caso base: chegou num espaco vazio, cria o novo no
        if no is None:
            return No(valor)

        # Menores vao pra esquerda, maiores vao pra direita
        if valor < no.valor:
            no.esquerda = self._inserir(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._inserir(no.direita, valor)

        return no

    # --- BUSCA ---
    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, no, valor):
        if no is None:
            return False
        if valor == no.valor:
            return True

        if valor < no.valor:
            return self._buscar(no.esquerda, valor)
        return self._buscar(no.direita, valor)

    # --- REMOCAO ---
    def remover(self, valor):
        self.raiz = self._remover(self.raiz, valor)

    def _remover(self, no, valor):
        if no is None:
            return None

        if valor < no.valor:
            no.esquerda = self._remover(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover(no.direita, valor)
        else:
            # Caso 1: no folha (sem filhos)
            if no.esquerda is None and no.direita is None:
                return None

            # Caso 2: no com apenas 1 filho
            if no.esquerda is None:
                return no.direita
            if no.direita is None:
                return no.esquerda

            # Caso 3: no com 2 filhos
            # Pega o menor valor da subarvore direita (sucessor)
            sucessor = self._menor_valor(no.direita)
            no.valor = sucessor.valor
            no.direita = self._remover(no.direita, sucessor.valor)

        return no

    def _menor_valor(self, no):
        while no.esquerda is not None:
            no = no.esquerda
        return no

    # --- PERCURSOS ---
    def em_ordem(self):
        lista = []
        self._em_ordem(self.raiz, lista)
        return lista

    def _em_ordem(self, no, lista):
        if no is not None:
            self._em_ordem(no.esquerda, lista)
            lista.append(no.valor)
            self._em_ordem(no.direita, lista)

    def pre_ordem(self):
        lista = []
        self._pre_ordem(self.raiz, lista)
        return lista

    def _pre_ordem(self, no, lista):
        if no is not None:
            lista.append(no.valor)
            self._pre_ordem(no.esquerda, lista)
            self._pre_ordem(no.direita, lista)

    def pos_ordem(self):
        lista = []
        self._pos_ordem(self.raiz, lista)
        return lista

    def _pos_ordem(self, no, lista):
        if no is not None:
            self._pos_ordem(no.esquerda, lista)
            self._pos_ordem(no.direita, lista)
            lista.append(no.valor)

    # Mostra a arvore no terminal para ajudar na visualizacao durante o video
    def imprimir(self, no=None, nivel=0, lado="Raiz"):
        if nivel == 0:
            no = self.raiz
            if no is None:
                print("Arvore vazia")
                return

        if no is not None:
            self.imprimir(no.direita, nivel + 1, "D")
            print("    " * nivel + f"[{lado}] {no.valor}")
            self.imprimir(no.esquerda, nivel + 1, "E")


if __name__ == "__main__":
    # Parte 1: Inserindo os valores do roteiro
    arvore = BST()
    valores = [50, 30, 70, 20, 40, 60, 80]

    for v in valores:
        arvore.inserir(v)

    print("1. Arvore montada:")
    arvore.imprimir()

    print("\n2. Percursos:")
    print("Em-ordem :", arvore.em_ordem())
    print("Pre-ordem:", arvore.pre_ordem())
    print("Pos-ordem:", arvore.pos_ordem())

    print("\n3. Buscas:")
    print("Buscar 40:", arvore.buscar(40))
    print("Buscar 99:", arvore.buscar(99))

    # Parte 2: Removendo o 30 (no com 2 filhos -> 40 assume o lugar)
    print("\n4. Removendo o 30 (2 filhos):")
    arvore.remover(30)
    arvore.imprimir()
    print("Em-ordem apos remover 30:", arvore.em_ordem())

    # Parte 3: Pior caso - inserindo valores ja ordenados
    print("\n5. Pior caso - inserindo [10, 20, 30, 40, 50]:")
    arvore_degenerada = BST()
    for v in [10, 20, 30, 40, 50]:
        arvore_degenerada.inserir(v)

    arvore_degenerada.imprimir()