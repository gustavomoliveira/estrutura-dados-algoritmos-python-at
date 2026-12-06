class No:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0
        self.passos = 0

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
        return ' -> '.join(valores)

    def insert_first(self, value):
        novo = No(value)
        novo.next = self.inicio
        self.inicio = novo
        if self.fim is None:
            self.fim = novo
        self.tamanho += 1

    def insert_last(self, value):
        novo = No(value)
        if self.inicio is None:
            self.inicio = novo
        else:
            self.fim.next = novo
        self.fim = novo
        self.tamanho += 1

    def search(self, value):
        atual = self.inicio
        posicao = 0
        while atual is not None:
            self.passos += 1
            if atual.value == value:
                return posicao
            atual = atual.next
            posicao += 1
        return -1

    def delete(self, value):
        anterior = None
        atual = self.inicio
        while atual is not None:
            self.passos += 1
            if atual.value == value:
                self._remover(anterior, atual)
                return
            anterior = atual
            atual = atual.next
        raise ValueError(f'valor {value} não encontrado na lista')

    def insert_at(self, index, value):
        self._validar_indice(index, self.tamanho)
        if index == 0:
            self.insert_first(value)
        elif index == self.tamanho:
            self.insert_last(value)
        else:
            anterior = self._no_em(index - 1)
            novo = No(value)
            novo.next = anterior.next
            anterior.next = novo
            self.tamanho += 1

    def delete_at(self, index):
        if self.tamanho == 0:
            raise IndexError('não é possível remover: a lista está vazia')
        self._validar_indice(index, self.tamanho - 1)
        if index == 0:
            self._remover(None, self.inicio)
        else:
            anterior = self._no_em(index - 1)
            self._remover(anterior, anterior.next)

    def _validar_indice(self, index, maximo):
        if not isinstance(index, int):
            raise TypeError(f'o índice deve ser um inteiro, e recebi {type(index).__name__}')
        if index < 0 or index > maximo:
            raise IndexError(f'índice {index} fora do intervalo (válido: 0 a {maximo})')

    def _no_em(self, posicao):
        atual = self.inicio
        self.passos += 1
        for _ in range(posicao):
            atual = atual.next
            self.passos += 1
        return atual

    def _remover(self, anterior, atual):
        if anterior is None:
            self.inicio = atual.next
        else:
            anterior.next = atual.next
        if atual is self.fim:
            self.fim = anterior
        self.tamanho -= 1


def inserir_fim_sem_cauda(lista, value):
    novo = No(value)
    if lista.inicio is None:
        lista.inicio = novo
    else:
        atual = lista.inicio
        lista.passos += 1
        while atual.next is not None:
            atual = atual.next
            lista.passos += 1
        atual.next = novo
    lista.fim = novo
    lista.tamanho += 1


def montar(valores):
    lista = SinglyLinkedList()
    for valor in valores:
        lista.insert_last(valor)
    return lista


def verificar(lista):
    contados = 0
    ultimo = None
    atual = lista.inicio
    while atual is not None:
        contados += 1
        ultimo = atual
        atual = atual.next
    return contados == lista.tamanho and ultimo is lista.fim


def tentar(lista, descricao, funcao, *argumentos):
    try:
        resultado = funcao(*argumentos)
        resposta = '' if resultado is None else f'-> {resultado}'
    except (IndexError, ValueError, TypeError) as erro:
        resposta = f'{type(erro).__name__}: {erro}'
    print(f'{descricao:<24}{str(lista):<40}{len(lista):<6}{str(verificar(lista)):<9}{resposta}')


def medir(operacao, n):
    lista = montar(range(n))
    lista.passos = 0
    if operacao == 'insert_first':
        lista.insert_first(-1)
    elif operacao == 'insert_last':
        lista.insert_last(-1)
    elif operacao == 'insert_at(meio)':
        lista.insert_at(n // 2, -1)
    elif operacao == 'delete_at(0)':
        lista.delete_at(0)
    elif operacao == 'delete_at(meio)':
        lista.delete_at(n // 2)
    elif operacao == 'delete_at(último)':
        lista.delete_at(n - 1)
    elif operacao == 'delete(último)':
        lista.delete(n - 1)
    elif operacao == 'search(último)':
        lista.search(n - 1)
    return lista.passos


def cabecalho():
    print(f'{"operação":<24}{"lista depois":<40}{"tam.":<6}{"íntegra":<9}{"resposta"}')
    print('-' * 100)


print('=== Parte 1: sequência de operações válidas ===')
cabecalho()
lista = SinglyLinkedList()
tentar(lista, 'len(lista)', len, lista)
tentar(lista, 'insert_first(20)', lista.insert_first, 20)
tentar(lista, 'insert_first(10)', lista.insert_first, 10)
tentar(lista, 'insert_last(30)', lista.insert_last, 30)
tentar(lista, 'insert_last(40)', lista.insert_last, 40)
tentar(lista, 'insert_at(2, 25)', lista.insert_at, 2, 25)
tentar(lista, 'insert_at(0, 5)', lista.insert_at, 0, 5)
tentar(lista, 'insert_at(6, 50)', lista.insert_at, 6, 50)
tentar(lista, 'search(25)', lista.search, 25)
tentar(lista, 'search(99)', lista.search, 99)
tentar(lista, 'delete(25)', lista.delete, 25)
tentar(lista, 'delete_at(0)', lista.delete_at, 0)
tentar(lista, 'delete_at(4)', lista.delete_at, 4)
tentar(lista, 'delete(40)', lista.delete, 40)
tentar(lista, 'insert_last(60)', lista.insert_last, 60)
tentar(lista, 'delete(10)', lista.delete, 10)
tentar(lista, 'delete(20)', lista.delete, 20)
tentar(lista, 'delete(30)', lista.delete, 30)
tentar(lista, 'delete(60)', lista.delete, 60)
tentar(lista, 'insert_last(1)', lista.insert_last, 1)
print()

print('=== Parte 2: casos de borda e erros ===')
cabecalho()
lista = montar([10, 20, 30])
tentar(lista, 'len(lista)', len, lista)
tentar(lista, 'insert_at(-1, 99)', lista.insert_at, -1, 99)
tentar(lista, 'insert_at(4, 99)', lista.insert_at, 4, 99)
tentar(lista, "insert_at('1', 99)", lista.insert_at, '1', 99)
tentar(lista, 'insert_at(1.5, 99)', lista.insert_at, 1.5, 99)
tentar(lista, 'delete_at(3)', lista.delete_at, 3)
tentar(lista, 'delete_at(-1)', lista.delete_at, -1)
tentar(lista, 'delete(99)', lista.delete, 99)
vazia = SinglyLinkedList()
tentar(vazia, 'vazia: delete_at(0)', vazia.delete_at, 0)
tentar(vazia, 'vazia: delete(1)', vazia.delete, 1)
tentar(vazia, 'vazia: search(1)', vazia.search, 1)
tentar(vazia, 'vazia: insert_at(1, 5)', vazia.insert_at, 1, 5)
tentar(vazia, 'vazia: insert_at(0, 5)', vazia.insert_at, 0, 5)
print()

print('=== Parte 3: busca linear (nós visitados) ===')
print(f'{"n":<10}{"alvo":<10}{"posição":<10}{"passos":<10}')
print('-' * 40)
for n in [100, 1000, 10000, 100000]:
    lista = montar(range(n))
    for nome, alvo in [('primeiro', 0), ('meio', n // 2), ('último', n - 1), ('ausente', -1)]:
        lista.passos = 0
        posicao = lista.search(alvo)
        print(f'{n:<10}{nome:<10}{posicao:<10}{lista.passos:<10}')
    print()

print('=== Parte 4: custo por operação (nós percorridos) ===')
print(f'{"operação":<22}{"n=100":>10}{"n=1000":>10}{"n=10000":>10}')
print('-' * 52)
for operacao in ['insert_first', 'insert_last', 'insert_at(meio)', 'delete_at(0)',
                 'delete_at(meio)', 'delete_at(último)', 'delete(último)', 'search(último)']:
    print(f'{operacao:<22}{medir(operacao, 100):>10}{medir(operacao, 1000):>10}{medir(operacao, 10000):>10}')
print()

print('=== Parte 5: ponteiro para a cauda em n inserções no fim ===')
print(f'{"n":<8}{"com cauda":<14}{"sem cauda":<14}{"n(n-1)/2":<12}{"íntegras":<10}')
print('-' * 58)
for n in [500, 1000, 2000]:
    com_cauda = SinglyLinkedList()
    sem_cauda = SinglyLinkedList()
    for valor in range(n):
        com_cauda.insert_last(valor)
        inserir_fim_sem_cauda(sem_cauda, valor)
    integras = verificar(com_cauda) and verificar(sem_cauda) and str(com_cauda) == str(sem_cauda)
    print(f'{n:<8}{com_cauda.passos:<14}{sem_cauda.passos:<14}{n * (n - 1) // 2:<12}{str(integras):<10}')