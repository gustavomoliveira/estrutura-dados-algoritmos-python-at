import random


def linear_search(arr, target):
    comparacoes = 0
    for i in range(len(arr)):
        comparacoes += 1
        if arr[i] == target:
            return i, comparacoes
    return -1, comparacoes


def binary_search(sorted_arr, target):
    esquerda = 0
    direita = len(sorted_arr) - 1
    comparacoes = 0

    while esquerda <= direita:
        meio = (esquerda + direita) // 2

        comparacoes += 1
        if sorted_arr[meio] == target:
            return meio, comparacoes

        comparacoes += 1
        if target < sorted_arr[meio]:
            direita = meio - 1
        else:
            esquerda = meio + 1

    return -1, comparacoes


def verificar_ordenacao(arr):
    comparacoes = 0
    for i in range(len(arr) - 1):
        comparacoes += 1
        if arr[i] > arr[i + 1]:
            return False, comparacoes
    return True, comparacoes


def busca_binaria_verificada(arr, target):
    ordenado, comparacoes = verificar_ordenacao(arr)
    if not ordenado:
        raise ValueError('O vetor não está ordenado, a busca binária não pode ser usada')
    return binary_search(arr, target)


def gerar_vetor(n, cenario):
    vetor = list(range(n))
    if cenario == 'reverso':
        vetor = list(range(n - 1, -1, -1))
    elif cenario == 'aleatorio':
        random.seed(42)
        random.shuffle(vetor)
    return vetor


def escolher_alvos(vetor):
    return {
        'primeiro': vetor[0],
        'meio': vetor[len(vetor) // 2],
        'ultimo': vetor[len(vetor) - 1],
        'ausente': -1,
    }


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
            self.fim = novo
        else:
            self.fim.next = novo
            self.fim = novo


def montar_lista(vetor):
    lista = SinglyLinkedList()
    for valor in vetor:
        lista.insert_last(valor)
    return lista


def busca_linear_lista(lista, alvo):
    comparacoes = 0
    posicao = 0
    atual = lista.inicio

    while atual is not None:
        comparacoes += 1
        if atual.value == alvo:
            return posicao, comparacoes
        atual = atual.next
        posicao += 1

    return -1, comparacoes


escalas = [100, 1000, 10000, 100000, 1000000]
cenarios = ['ordenado', 'reverso', 'aleatorio']

print('=== Parte 1 - Busca linear x binária (comparações) ===')
print(f'{"n":<10}{"cenário":<10}{"alvo":<10}{"linear":<10}{"binária":<10}{"verificação":<12}')
print('-' * 62)
for n in escalas:
    for cenario in cenarios:
        vetor = gerar_vetor(n, cenario)
        ordenado, comparacoes_verificacao = verificar_ordenacao(vetor)
        for nome_alvo, alvo in escolher_alvos(vetor).items():
            posicao_linear, comparacoes_linear = linear_search(vetor, alvo)
            try:
                posicao_binaria, comparacoes_binaria = busca_binaria_verificada(vetor, alvo)
            except ValueError:
                comparacoes_binaria = 'erro'
            print(f'{n:<10}{cenario:<10}{nome_alvo:<10}{comparacoes_linear:<10}{comparacoes_binaria:<10}{comparacoes_verificacao:<12}')
    print()

print('=== Parte 2 - Array x lista encadeada (comparações) ===')
print(f'{"n":<10}{"alvo":<10}{"array":<10}{"lista":<10}')
print('-' * 40)
for n in escalas:
    vetor = gerar_vetor(n, 'ordenado')
    lista = montar_lista(vetor)
    for nome_alvo, alvo in escolher_alvos(vetor).items():
        posicao_array, comparacoes_array = linear_search(vetor, alvo)
        posicao_lista, comparacoes_lista = busca_linear_lista(lista, alvo)
        print(f'{n:<10}{nome_alvo:<10}{comparacoes_array:<10}{comparacoes_lista:<10}')
    print()