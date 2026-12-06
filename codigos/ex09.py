import random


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


def trocar(lista, i, j, contagem):
    if i != j:
        auxiliar = lista[i]
        lista[i] = lista[j]
        lista[j] = auxiliar
        contagem['copias'] += 3


def particionar(lista, inicio, fim, contagem):
    pivo = lista[fim]
    posicao = inicio

    for atual in range(inicio, fim):
        contagem['comparacoes'] += 1
        if lista[atual] < pivo:
            trocar(lista, posicao, atual, contagem)
            posicao += 1

    trocar(lista, posicao, fim, contagem)
    return posicao


def insertion_sort(lista, inicio, fim, contagem):
    for i in range(inicio + 1, fim + 1):
        chave = lista[i]
        contagem['copias'] += 1
        j = i - 1

        while j >= inicio:
            contagem['comparacoes'] += 1
            if lista[j] <= chave:
                break
            lista[j + 1] = lista[j]
            contagem['copias'] += 1
            j -= 1

        lista[j + 1] = chave
        contagem['copias'] += 1


def ordenar(lista, inicio, fim, short, contagem):
    if fim - inicio + 1 <= short:
        insertion_sort(lista, inicio, fim, contagem)
        return

    posicao_pivo = particionar(lista, inicio, fim, contagem)
    ordenar(lista, inicio, posicao_pivo - 1, short, contagem)
    ordenar(lista, posicao_pivo + 1, fim, short, contagem)


def quicksort(arr, short):
    resultado = arr.copy()
    contagem = {'comparacoes': 0, 'copias': 0}
    ordenar(resultado, 0, len(resultado) - 1, short, contagem)
    return resultado, contagem['comparacoes'], contagem['copias']


def selecionar(lista, inicio, fim, indice, contagem):
    posicao_pivo = particionar(lista, inicio, fim, contagem)

    if posicao_pivo == indice:
        return lista[posicao_pivo]

    if indice < posicao_pivo:
        return selecionar(lista, inicio, posicao_pivo - 1, indice, contagem)

    return selecionar(lista, posicao_pivo + 1, fim, indice, contagem)


def quickselect(arr, goal_index):
    resultado = arr.copy()
    contagem = {'comparacoes': 0, 'copias': 0}
    valor = selecionar(resultado, 0, len(resultado) - 1, goal_index, contagem)
    return valor, contagem['comparacoes'], contagem['copias']


class No:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def insert_last(self, value):
        novo = No(value)
        if self.inicio is None:
            self.inicio = novo
        else:
            self.fim.next = novo
        self.fim = novo


def montar_lista(vetor):
    lista = SinglyLinkedList()
    for valor in vetor:
        lista.insert_last(valor)
    return lista


def valores(lista):
    resultado = []
    atual = lista.inicio
    while atual is not None:
        resultado.append(atual.value)
        atual = atual.next
    return resultado


def particionar_lista(lista, pivo, contagem):
    menores = SinglyLinkedList()
    iguais = SinglyLinkedList()
    maiores = SinglyLinkedList()

    atual = lista.inicio
    while atual is not None:
        contagem['comparacoes'] += 1
        if atual.value < pivo:
            menores.insert_last(atual.value)
        else:
            contagem['comparacoes'] += 1
            if atual.value == pivo:
                iguais.insert_last(atual.value)
            else:
                maiores.insert_last(atual.value)
        contagem['copias'] += 1
        atual = atual.next

    return menores, iguais, maiores


tamanhos = [200, 400, 800]

print('=== Parte 1: QuickSort com Insertion Sort nos trechos curtos ===')
print(f'{"n":<8}{"padrão":<16}{"short":<8}{"comparações":<14}{"cópias":<10}{"ordenou":<8}')
print('-' * 64)
for n in tamanhos:
    for padrao in ['ordenado', 'reverso', 'quase_ordenado', 'aleatorio']:
        lista = gerar_lista(n, padrao)
        for short in [1, 10, 50]:
            resultado, comparacoes, copias = quicksort(lista, short)
            print(f'{n:<8}{padrao:<16}{short:<8}{comparacoes:<14}{copias:<10}{str(resultado == sorted(lista)):<8}')
    print()

print('=== Parte 2: QuickSelect (mediana) x ordenar tudo ===')
print(f'{"n":<8}{"padrão":<12}{"select comp.":<14}{"select cóp.":<13}{"sort comp.":<12}{"sort cóp.":<11}{"correto":<8}')
print('-' * 78)
for n in tamanhos:
    for padrao in ['aleatorio', 'ordenado']:
        lista = gerar_lista(n, padrao)
        indice = n // 2
        valor, comparacoes_select, copias_select = quickselect(lista, indice)
        _, comparacoes_sort, copias_sort = quicksort(lista, 1)
        correto = valor == sorted(lista)[indice]
        print(f'{n:<8}{padrao:<12}{comparacoes_select:<14}{copias_select:<13}{comparacoes_sort:<12}{copias_sort:<11}{str(correto):<8}')
    print()

print('=== Parte 3: partição em lista encadeada ===')
base = [5, 3, 8, 5, 1, 9, 5, 7, 2]
print(f'Lista: {base}')
print(f'{"pivô":<7}{"menores":<30}{"iguais":<12}{"maiores":<30}{"confere":<8}')
print('-' * 87)
casos = [
    (5, ([3, 1, 2], [5, 5, 5], [8, 9, 7])),
    (10, (base, [], [])),
    (0, ([], [], base)),
]
for pivo, esperado in casos:
    menores, iguais, maiores = particionar_lista(montar_lista(base), pivo, {'comparacoes': 0, 'copias': 0})
    obtido = (valores(menores), valores(iguais), valores(maiores))
    print(f'{pivo:<7}{str(obtido[0]):<30}{str(obtido[1]):<12}{str(obtido[2]):<30}{str(obtido == esperado):<8}')
print()

print('=== Parte 4: uma partição no array x na lista encadeada (pivô = último) ===')
print(f'{"n":<8}{"array comp.":<14}{"array cóp.":<13}{"lista comp.":<14}{"lista cóp.":<11}')
print('-' * 60)
for n in tamanhos:
    lista = gerar_lista(n, 'aleatorio')

    contagem_array = {'comparacoes': 0, 'copias': 0}
    particionar(lista.copy(), 0, n - 1, contagem_array)

    contagem_lista = {'comparacoes': 0, 'copias': 0}
    particionar_lista(montar_lista(lista), lista[n - 1], contagem_lista)

    print(f'{n:<8}{contagem_array["comparacoes"]:<14}{contagem_array["copias"]:<13}{contagem_lista["comparacoes"]:<14}{contagem_lista["copias"]:<11}')