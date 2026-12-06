import random


# Parte 1 - Deduplicação

def deduplicate_slow(arr):
    resultado = []
    comparacoes = 0

    for elemento in arr:
        repetido = False

        for guardado in resultado:
            comparacoes += 1
            if guardado == elemento:
                repetido = True
                break

        if not repetido:
            resultado.append(elemento)

    return resultado, comparacoes


def deduplicate_fast(arr):
    vistos = {}
    resultado = []
    consultas = 0

    for elemento in arr:
        consultas += 1
        if elemento not in vistos:
            vistos[elemento] = True
            resultado.append(elemento)

    return resultado, consultas


def gerar_lista(n, padrao):
    random.seed(42)
    if padrao == 'distintos':
        return random.sample(range(n * 10), n)
    lista = []
    for _ in range(n):
        lista.append(random.randint(0, n // 10))
    return lista


# Parte 2 - k_smallest (A: QuickSort, B: QuickSelect)

def particionar(lista, inicio, fim, contagem):
    pivo = lista[fim]
    posicao = inicio

    for atual in range(inicio, fim):
        contagem['comparacoes'] += 1
        if lista[atual] < pivo:
            auxiliar = lista[posicao]
            lista[posicao] = lista[atual]
            lista[atual] = auxiliar
            posicao += 1

    auxiliar = lista[posicao]
    lista[posicao] = lista[fim]
    lista[fim] = auxiliar

    return posicao


def ordenar(lista, inicio, fim, contagem):
    if inicio >= fim:
        return

    posicao_pivo = particionar(lista, inicio, fim, contagem)
    ordenar(lista, inicio, posicao_pivo - 1, contagem)
    ordenar(lista, posicao_pivo + 1, fim, contagem)


def quicksort(lista):
    resultado = lista.copy()
    contagem = {'comparacoes': 0}
    ordenar(resultado, 0, len(resultado) - 1, contagem)
    return resultado, contagem['comparacoes']


def selecionar(lista, inicio, fim, indice, contagem):
    posicao_pivo = particionar(lista, inicio, fim, contagem)

    if posicao_pivo == indice:
        return

    if indice < posicao_pivo:
        selecionar(lista, inicio, posicao_pivo - 1, indice, contagem)
    else:
        selecionar(lista, posicao_pivo + 1, fim, indice, contagem)


def quickselect(lista, indice):
    resultado = lista.copy()
    contagem = {'comparacoes': 0}
    selecionar(resultado, 0, len(resultado) - 1, indice, contagem)
    return resultado, contagem['comparacoes']


def k_smallest_a(arr, k):
    arr_ordenado, comparacoes = quicksort(arr)
    return arr_ordenado[:k], comparacoes


def k_smallest_b(arr, k):
    arr_particionado, comparacoes = quickselect(arr, k - 1)
    return arr_particionado[:k], comparacoes


# Parte 3 - k_smallest com BST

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


def montar_arvore(lista):
    arvore = BinarySearchTree()
    for valor in lista:
        arvore.inserir(valor)
    return arvore


def percorrer_ate_k(no, k, resultado, contagem):
    if no is None or len(resultado) == k:
        return

    contagem['visitados'] += 1
    percorrer_ate_k(no.esquerda, k, resultado, contagem)

    if len(resultado) < k:
        resultado.append(no.valor)
        percorrer_ate_k(no.direita, k, resultado, contagem)


def k_smallest_bst(root, k):
    resultado = []
    contagem = {'visitados': 0}
    percorrer_ate_k(root, k, resultado, contagem)
    return resultado, contagem['visitados']


# Execução

print('=== Parte 1 - Testes de equivalência ===')
print(f'{"caso":<22}{"entrada":<28}{"lenta":<16}{"rápida":<16}{"iguais":<8}')
print('-' * 90)

casos = [
    ('sem repetidos', [3, 1, 2]),
    ('todos iguais', [7, 7, 7, 7]),
    ('repetidos espalhados', [4, 2, 4, 9, 2, 1, 9]),
    ('ordem dos primeiros', ['b', 'a', 'b', 'c', 'a']),
    ('lista vazia', []),
]

for nome, entrada in casos:
    resultado_lento, _ = deduplicate_slow(entrada)
    resultado_rapido, _ = deduplicate_fast(entrada)
    iguais = resultado_lento == resultado_rapido
    print(f'{nome:<22}{str(entrada):<28}{str(resultado_lento):<16}{str(resultado_rapido):<16}{str(iguais):<8}')
print()

print('=== Parte 1 - Comparações da lenta x consultas da rápida ===')
print(f'{"n":<8}{"padrão":<12}{"lenta":<12}{"rápida":<10}{"iguais":<8}')
print('-' * 50)
for n in [500, 1000, 2000, 4000]:
    for padrao in ['distintos', 'repetidos']:
        lista = gerar_lista(n, padrao)
        resultado_lento, comparacoes = deduplicate_slow(lista)
        resultado_rapido, consultas = deduplicate_fast(lista)
        iguais = resultado_lento == resultado_rapido
        print(f'{n:<8}{padrao:<12}{comparacoes:<12}{consultas:<10}{str(iguais):<8}')
    print()

print('=== Parte 2 - k_smallest: A (QuickSort) x B (QuickSelect) ===')
print(f'{"n":<8}{"k":<8}{"A comp.":<10}{"B comp.":<10}{"iguais":<8}')
print('-' * 44)
for n in [1000, 2000, 4000, 8000]:
    lista = gerar_lista(n, 'distintos')
    for k in [1, n // 10, n // 2, n - 1]:
        menores_a, comparacoes_a = k_smallest_a(lista, k)
        menores_b, comparacoes_b = k_smallest_b(lista, k)
        iguais = sorted(menores_b) == menores_a
        print(f'{n:<8}{k:<8}{comparacoes_a:<10}{comparacoes_b:<10}{str(iguais):<8}')
    print()

print('=== Parte 3 - k_smallest_bst: BST aleatória x BST degenerada ===')
print(f'{"n":<8}{"árvore":<14}{"k":<8}{"inserção":<12}{"visitados":<12}{"iguais":<8}')
print('-' * 62)
for n in [100, 200, 400, 800]:
    entradas = [
        ('aleatória', gerar_lista(n, 'distintos')),
        ('decrescente', list(range(n, 0, -1))),
    ]
    for nome, lista in entradas:
        arvore = montar_arvore(lista)
        for k in [1, n // 2]:
            menores, visitados = k_smallest_bst(arvore.raiz, k)
            iguais = menores == sorted(lista)[:k]
            print(f'{n:<8}{nome:<14}{k:<8}{arvore.comparacoes:<12}{visitados:<12}{str(iguais):<8}')
    print()