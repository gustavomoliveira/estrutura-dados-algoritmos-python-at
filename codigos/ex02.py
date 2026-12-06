import random


def bubble_sort(lista):
    resultado = lista.copy()
    comparacoes = 0
    copias = 0

    for ultimo in range(len(resultado) - 1, 0, -1):
        for posicao in range(ultimo):
            comparacoes += 1
            if resultado[posicao] > resultado[posicao + 1]:
                guardado = resultado[posicao]
                resultado[posicao] = resultado[posicao + 1]
                resultado[posicao + 1] = guardado
                copias += 3

    return resultado, comparacoes, copias


def selection_sort(lista):
    resultado = lista.copy()
    comparacoes = 0
    copias = 0

    for i in range(len(resultado) - 1):
        indice_menor = i

        for j in range(i + 1, len(resultado)):
            comparacoes += 1
            if resultado[j] < resultado[indice_menor]:
                indice_menor = j

        if indice_menor != i:
            auxiliar = resultado[i]
            resultado[i] = resultado[indice_menor]
            resultado[indice_menor] = auxiliar
            copias += 3

    return resultado, comparacoes, copias


def insertion_sort(lista):
    resultado = lista.copy()
    comparacoes = 0
    copias = 0

    for i in range(1, len(resultado)):
        chave = resultado[i]
        copias += 1
        j = i - 1

        while j >= 0:
            comparacoes += 1
            if resultado[j] <= chave:
                break
            resultado[j + 1] = resultado[j]
            copias += 1
            j -= 1

        resultado[j + 1] = chave
        copias += 1

    return resultado, comparacoes, copias


def gerar_lista(n, padrao):
    lista = list(range(n))
    if padrao == 'reverso':
        lista = list(range(n - 1, -1, -1))
    elif padrao == 'quase_ordenado':
        for k in range(0, n - 1, 20):
            lista[k] = k + 1
            lista[k + 1] = k
    elif padrao == 'aleatorio':
        random.seed(42)
        random.shuffle(lista)
    return lista


class NoArvore:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


class BinarySearchTree:
    def __init__(self):
        self.raiz = None
        self.comparacoes = 0

    def inserir(self, valor):
        novo = NoArvore(valor)
        if self.raiz is None:
            self.raiz = novo
            return

        atual = self.raiz
        while True:
            self.comparacoes += 1
            if valor < atual.valor:
                if atual.esquerda is None:
                    atual.esquerda = novo
                    return
                atual = atual.esquerda
            else:
                if atual.direita is None:
                    atual.direita = novo
                    return
                atual = atual.direita

    def percorrer_em_ordem(self, no, resultado):
        if no is not None:
            self.percorrer_em_ordem(no.esquerda, resultado)
            resultado.append(no.valor)
            self.percorrer_em_ordem(no.direita, resultado)

    def em_ordem(self):
        resultado = []
        self.percorrer_em_ordem(self.raiz, resultado)
        return resultado


def ordenar_com_arvore(lista):
    arvore = BinarySearchTree()
    for valor in lista:
        arvore.inserir(valor)
    resultado = arvore.em_ordem()
    return resultado, arvore.comparacoes, len(resultado)


tamanhos = [100, 200, 400, 800]
padroes = ['ordenado', 'reverso', 'quase_ordenado', 'aleatorio']

print('=== Parte 1 - Bubble, Selection e Insertion ===')
print(f'{"n":<8}{"padrão":<16}{"algoritmo":<12}{"comparações":<14}{"cópias":<10}')
print('-' * 60)
for n in tamanhos:
    for padrao in padroes:
        lista = gerar_lista(n, padrao)

        _, comparacoes, copias = bubble_sort(lista)
        print(f'{n:<8}{padrao:<16}{"bubble":<12}{comparacoes:<14}{copias:<10}')

        _, comparacoes, copias = selection_sort(lista)
        print(f'{n:<8}{padrao:<16}{"selection":<12}{comparacoes:<14}{copias:<10}')

        _, comparacoes, copias = insertion_sort(lista)
        print(f'{n:<8}{padrao:<16}{"insertion":<12}{comparacoes:<14}{copias:<10}')
    print()

print('=== Parte 2 - Insertion Sort x ordenação por BST ===')
print(f'{"n":<8}{"padrão":<16}{"ins. comp.":<12}{"ins. cóp.":<11}{"bst comp.":<12}{"bst cóp.":<10}{"ordenou":<8}')
print('-' * 77)
for n in tamanhos:
    for padrao in padroes:
        lista = gerar_lista(n, padrao)
        _, comparacoes_insertion, copias_insertion = insertion_sort(lista)
        resultado_arvore, comparacoes_arvore, copias_arvore = ordenar_com_arvore(lista)
        ordenou = resultado_arvore == sorted(lista)
        print(f'{n:<8}{padrao:<16}{comparacoes_insertion:<12}{copias_insertion:<11}{comparacoes_arvore:<12}{copias_arvore:<10}{str(ordenou):<8}')
    print()