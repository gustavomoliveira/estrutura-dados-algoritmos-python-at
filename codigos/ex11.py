import random
import time


class NoDuplo:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def __len__(self):
        return self.tamanho

    def __str__(self):
        valores = []
        atual = self.inicio
        while atual is not None:
            valores.append(str(atual.value))
            atual = atual.next
        if not valores:
            return '(vazia)'
        return ' <-> '.join(valores)

    def is_empty(self):
        return self.tamanho == 0

    def insert_first(self, value):
        novo = NoDuplo(value)
        novo.next = self.inicio
        if self.inicio is None:
            self.fim = novo
        else:
            self.inicio.prev = novo
        self.inicio = novo
        self.tamanho += 1

    def insert_last(self, value):
        novo = NoDuplo(value)
        novo.prev = self.fim
        if self.fim is None:
            self.inicio = novo
        else:
            self.fim.next = novo
        self.fim = novo
        self.tamanho += 1

    def delete_first(self):
        if self.is_empty():
            raise IndexError('a lista está vazia')
        removido = self.inicio
        self.inicio = removido.next
        if self.inicio is None:
            self.fim = None
        else:
            self.inicio.prev = None
        self.tamanho -= 1
        return removido.value

    def delete_last(self):
        if self.is_empty():
            raise IndexError('a lista está vazia')
        removido = self.fim
        self.fim = removido.prev
        if self.fim is None:
            self.inicio = None
        else:
            self.fim.next = None
        self.tamanho -= 1
        return removido.value


class Deque:
    def __init__(self):
        self.lista = DoublyLinkedList()

    def __len__(self):
        return len(self.lista)

    def is_empty(self):
        return self.lista.is_empty()

    def insert_left(self, value):
        self.lista.insert_first(value)

    def insert_right(self, value):
        self.lista.insert_last(value)

    def remove_left(self):
        self._conferir()
        return self.lista.delete_first()

    def remove_right(self):
        self._conferir()
        return self.lista.delete_last()

    def peek_left(self):
        self._conferir()
        return self.lista.inicio.value

    def peek_right(self):
        self._conferir()
        return self.lista.fim.value

    def _conferir(self):
        if self.lista.is_empty():
            raise IndexError('o deque está vazio')


def verificar(lista):
    contados = 0
    anterior = None
    atual = lista.inicio
    while atual is not None:
        if atual.prev is not anterior:
            return False
        contados += 1
        anterior = atual
        atual = atual.next
    return contados == lista.tamanho and anterior is lista.fim


def ao_contrario(lista):
    valores = []
    atual = lista.fim
    while atual is not None:
        valores.append(str(atual.value))
        atual = atual.prev
    if not valores:
        return '(vazia)'
    return ' <-> '.join(valores)


def tentar(lista, descricao, funcao, *argumentos):
    try:
        resultado = funcao(*argumentos)
        resposta = '' if resultado is None else f'-> {resultado}'
    except IndexError as erro:
        resposta = f'IndexError: {erro}'
    print(f'{descricao:<24}{str(lista):<30}{ao_contrario(lista):<30}{len(lista):<6}{str(verificar(lista)):<9}{resposta}')


def cabecalho():
    print(f'{"operação":<24}{"esquerda -> direita":<30}{"direita -> esquerda":<30}{"tam.":<6}{"íntegra":<9}{"resposta"}')
    print('-' * 112)


def gerar_sequencia(cenario, n):
    if cenario == 'fila':
        return ['insert_right'] * n + ['remove_left'] * n
    if cenario == 'pilha na direita':
        return ['insert_right'] * n + ['remove_right'] * n
    if cenario == 'pilha na esquerda':
        return ['insert_left'] * n + ['remove_left'] * n
    if cenario == 'pontas alternadas':
        return ['insert_left', 'insert_right'] * (n // 2) + ['remove_left', 'remove_right'] * (n // 2)

    random.seed(42)
    operacoes = []
    tamanho = 0
    for _ in range(2 * n):
        opcoes = ['insert_left', 'insert_right']
        if tamanho > 0:
            opcoes = opcoes + ['remove_left', 'remove_right', 'peek_left', 'peek_right']
        operacao = random.choice(opcoes)
        if operacao.startswith('insert'):
            tamanho += 1
        elif operacao.startswith('remove'):
            tamanho -= 1
        operacoes.append(operacao)
    return operacoes


def aplicar(deque, modelo, operacao, valor):
    if operacao == 'insert_left':
        deque.insert_left(valor)
        modelo.insert(0, valor)
        return True
    if operacao == 'insert_right':
        deque.insert_right(valor)
        modelo.append(valor)
        return True
    if operacao == 'remove_left':
        return deque.remove_left() == modelo.pop(0)
    if operacao == 'remove_right':
        return deque.remove_right() == modelo.pop()
    if operacao == 'peek_left':
        return deque.peek_left() == modelo[0]
    return deque.peek_right() == modelo[-1]


def rodar(operacoes):
    deque = Deque()
    modelo = []
    maior = 0
    divergencias = 0
    invalidas = 0
    for valor, operacao in enumerate(operacoes):
        if not aplicar(deque, modelo, operacao, valor):
            divergencias += 1
        if not verificar(deque.lista):
            invalidas += 1
        maior = max(maior, len(deque))
    return maior, divergencias, invalidas, len(deque)


def tempo_deque(n):
    deque = Deque()
    inicio = time.perf_counter()
    for valor in range(n):
        deque.insert_right(valor)
    for _ in range(n):
        deque.remove_left()
    return time.perf_counter() - inicio


def tempo_lista(n):
    lista = []
    inicio = time.perf_counter()
    for valor in range(n):
        lista.append(valor)
    for _ in range(n):
        lista.pop(0)
    return time.perf_counter() - inicio


print('=== Parte 1: operações alternando as duas pontas ===')
cabecalho()
deque = Deque()
tentar(deque.lista, 'deque criado', deque.is_empty)
tentar(deque.lista, 'insert_right(1)', deque.insert_right, 1)
tentar(deque.lista, 'insert_right(2)', deque.insert_right, 2)
tentar(deque.lista, 'insert_left(0)', deque.insert_left, 0)
tentar(deque.lista, 'insert_left(-1)', deque.insert_left, -1)
tentar(deque.lista, 'peek_left()', deque.peek_left)
tentar(deque.lista, 'peek_right()', deque.peek_right)
tentar(deque.lista, 'remove_left()', deque.remove_left)
tentar(deque.lista, 'remove_right()', deque.remove_right)
tentar(deque.lista, 'insert_right(3)', deque.insert_right, 3)
tentar(deque.lista, 'remove_left()', deque.remove_left)
tentar(deque.lista, 'remove_left()', deque.remove_left)
tentar(deque.lista, 'remove_right()', deque.remove_right)
tentar(deque.lista, 'is_empty()', deque.is_empty)
tentar(deque.lista, 'insert_left(9)', deque.insert_left, 9)
tentar(deque.lista, 'peek_right()', deque.peek_right)
tentar(deque.lista, 'remove_right()', deque.remove_right)
tentar(deque.lista, 'insert_right(7)', deque.insert_right, 7)
tentar(deque.lista, 'remove_left()', deque.remove_left)
print()

print('=== Parte 2: deque vazio e lista vazia ===')
cabecalho()
deque = Deque()
tentar(deque.lista, 'remove_left()', deque.remove_left)
tentar(deque.lista, 'remove_right()', deque.remove_right)
tentar(deque.lista, 'peek_left()', deque.peek_left)
tentar(deque.lista, 'peek_right()', deque.peek_right)
lista = DoublyLinkedList()
tentar(lista, 'lista: delete_first()', lista.delete_first)
tentar(lista, 'lista: delete_last()', lista.delete_last)
tentar(lista, 'lista: insert_first(5)', lista.insert_first, 5)
tentar(lista, 'lista: delete_last()', lista.delete_last)
print()

print('=== Parte 3: sequências longas com invariantes verificados a cada operação ===')
print(f'{"cenário":<22}{"operações":<12}{"tamanho máx.":<15}{"divergências":<14}{"estruturas inválidas":<22}{"tamanho final":<14}')
print('-' * 99)
for cenario in ['fila', 'pilha na direita', 'pilha na esquerda', 'pontas alternadas', 'aleatória']:
    operacoes = gerar_sequencia(cenario, 1000)
    maior, divergencias, invalidas, final = rodar(operacoes)
    print(f'{cenario:<22}{len(operacoes):<12}{maior:<15}{divergencias:<14}{invalidas:<22}{final:<14}')
print()

print('=== Parte 4: n inserções à direita e n remoções à esquerda (tempo em segundos) ===')
print(f'{"n":<10}{"deque (s)":<14}{"µs por op.":<14}{"list.pop(0) (s)":<18}{"µs por op.":<12}')
print('-' * 68)
for n in [10000, 50000, 100000]:
    segundos_deque = tempo_deque(n)
    segundos_lista = tempo_lista(n)
    print(f'{n:<10}{segundos_deque:<14.4f}{segundos_deque / (2 * n) * 1e6:<14.3f}{segundos_lista:<18.4f}{segundos_lista / (2 * n) * 1e6:<12.3f}')