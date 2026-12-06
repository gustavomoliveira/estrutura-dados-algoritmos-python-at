OPERADORES = ('+', '-', '*')


class ErroOverflow(Exception):
    pass


class ErroUnderflow(Exception):
    pass


class ErroExpressao(Exception):
    pass


class Stack:
    def __init__(self, capacidade):
        self.__capacidade = capacidade
        self.__itens = [None] * capacidade
        self.__tamanho = 0

    def __len__(self):
        return self.__tamanho

    def esta_vazia(self):
        return self.__tamanho == 0

    def esta_cheia(self):
        return self.__tamanho == self.__capacidade

    def empilhar(self, valor):
        if self.esta_cheia():
            raise ErroOverflow('a pilha está cheia')
        self.__itens[self.__tamanho] = valor
        self.__tamanho += 1

    def desempilhar(self):
        if self.esta_vazia():
            raise ErroUnderflow('a pilha está vazia')
        self.__tamanho -= 1
        valor = self.__itens[self.__tamanho]
        self.__itens[self.__tamanho] = None
        return valor

    def estado(self):
        return f'itens={self.__itens}  tamanho={self.__tamanho}'


class Queue:
    def __init__(self, capacidade):
        self.__capacidade = capacidade
        self.__itens = [None] * capacidade
        self.__inicio = 0
        self.__fim = 0
        self.__tamanho = 0

    def esta_vazia(self):
        return self.__tamanho == 0

    def esta_cheia(self):
        return self.__tamanho == self.__capacidade

    def enfileirar(self, valor):
        if self.esta_cheia():
            raise ErroOverflow('a fila está cheia')
        self.__itens[self.__fim] = valor
        self.__fim = (self.__fim + 1) % self.__capacidade
        self.__tamanho += 1

    def desenfileirar(self):
        if self.esta_vazia():
            raise ErroUnderflow('a fila está vazia')
        valor = self.__itens[self.__inicio]
        self.__itens[self.__inicio] = None
        self.__inicio = (self.__inicio + 1) % self.__capacidade
        self.__tamanho -= 1
        return valor

    def estado(self):
        return f'itens={self.__itens}  inicio={self.__inicio}  fim={self.__fim}  tamanho={self.__tamanho}'


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def aplicar(operador, esquerda, direita):
    if operador == '+':
        return esquerda + direita
    if operador == '-':
        return esquerda - direita
    return esquerda * direita


def construir_arvore(posfixa):
    tokens = posfixa.split()
    pilha = Stack(len(tokens))

    for token in tokens:
        if token in OPERADORES:
            if len(pilha) < 2:
                raise ErroExpressao(f'o operador {token} não tem operandos suficientes')
            direita = pilha.desempilhar()
            esquerda = pilha.desempilhar()
            pilha.empilhar(No(token, esquerda, direita))
        else:
            pilha.empilhar(No(int(token)))

    if len(pilha) != 1:
        raise ErroExpressao(f'a expressão termina com {len(pilha)} itens na pilha, e deveria terminar com 1')
    return pilha.desempilhar()


def avaliar_recursivo(no):
    if no.esquerda is None:
        return no.valor
    esquerda = avaliar_recursivo(no.esquerda)
    direita = avaliar_recursivo(no.direita)
    return aplicar(no.valor, esquerda, direita)


def avaliar_iterativo(posfixa):
    tokens = posfixa.split()
    pilha = Stack(len(tokens))

    for token in tokens:
        if token in OPERADORES:
            direita = pilha.desempilhar()
            esquerda = pilha.desempilhar()
            pilha.empilhar(aplicar(token, esquerda, direita))
        else:
            pilha.empilhar(int(token))

    return pilha.desempilhar()


print('=== Parte 1: Stack com capacidade 2 ===')
print()

pilha = Stack(2)
print(f'Pilha criada  ->  {pilha.estado()}')

operacoes = [
    ('empilhar', 10),
    ('empilhar', 20),
    ('empilhar', 30),
    ('desempilhar', None),
    ('desempilhar', None),
    ('desempilhar', None),
]

for nome, valor in operacoes:
    try:
        if nome == 'empilhar':
            pilha.empilhar(valor)
            descricao = f'empilhar({valor})'
        else:
            removido = pilha.desempilhar()
            descricao = f'desempilhar() devolveu {removido}'
    except (ErroOverflow, ErroUnderflow) as erro:
        descricao = f'{nome} -> {type(erro).__name__}: {erro}'
    print(f'{descricao:<55}{pilha.estado()}')

print()
print('=== Parte 2: Queue com capacidade 3 e wraparound ===')
print()

fila = Queue(3)
print(f'Fila criada  ->  {fila.estado()}')

operacoes = [
    ('enfileirar', 'A'),
    ('enfileirar', 'B'),
    ('enfileirar', 'C'),
    ('enfileirar', 'X'),
    ('desenfileirar', None),
    ('enfileirar', 'D'),
    ('desenfileirar', None),
    ('desenfileirar', None),
    ('desenfileirar', None),
    ('desenfileirar', None),
]

saidas = []
for nome, valor in operacoes:
    try:
        if nome == 'enfileirar':
            fila.enfileirar(valor)
            descricao = f'enfileirar({valor})'
        else:
            removido = fila.desenfileirar()
            saidas.append(removido)
            descricao = f'desenfileirar() devolveu {removido}'
    except (ErroOverflow, ErroUnderflow) as erro:
        descricao = f'{nome} -> {type(erro).__name__}: {erro}'
    print(f'{descricao:<55}{fila.estado()}')

print()
print(f'Ordem em que saíram: {saidas}  (entraram A, B, C, D)')

print()
print('=== Parte 3: expressões válidas ===')
print()

validas = [
    ('42', 42),
    ('3 4 +', 7),
    ('2 3 4 * +', 14),
    ('5 1 2 + 4 * + 3 -', 14),
]

print(f'{"Expressão":<22}{"Recursivo":>10}{"Iterativo":>11}{"Esperado":>10}')
print('-' * 53)
for posfixa, esperado in validas:
    recursivo = avaliar_recursivo(construir_arvore(posfixa))
    iterativo = avaliar_iterativo(posfixa)
    print(f'{posfixa:<22}{recursivo:>10}{iterativo:>11}{esperado:>10}')

print()
print('=== Parte 4: entradas inválidas ===')
print()

invalidas = ['3 +', '3 4 + +', '3 4', '']

print(f'{"Expressão":<12}{"Resultado"}')
print('-' * 80)
for posfixa in invalidas:
    try:
        construir_arvore(posfixa)
        descricao = 'aceita'
    except ErroExpressao as erro:
        descricao = f'ErroExpressao: {erro}'
    print(f'{posfixa!r:<12}{descricao}')

print()
print('=== Parte 5: árvore profunda e limite de recursão ===')
print()

print(f'{"Operadores":<12}{"Recursivo":>16}{"Iterativo":>12}')
print('-' * 40)
for n in [500, 2000]:
    posfixa = '1' + ' 1 +' * n

    try:
        recursivo = avaliar_recursivo(construir_arvore(posfixa))
    except RecursionError:
        recursivo = 'RecursionError'

    iterativo = avaliar_iterativo(posfixa)
    print(f'{n:<12}{recursivo:>16}{iterativo:>12}')