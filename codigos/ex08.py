class No:
    def __init__(self, chave, valor):
        self.chave = chave
        self.valor = valor
        self.proximo = None


class HashTableChained:
    def __init__(self):
        self.__capacidade = 10
        self.__tamanho = 0
        self.__buckets = [None] * self.__capacidade

    def __len__(self):
        return self.__tamanho

    def __buscar(self, chave):
        atual = self.__buckets[chave % self.__capacidade]
        while atual is not None:
            if atual.chave == chave:
                return atual
            atual = atual.proximo
        return None

    def __inserir_no_inicio(self, chave, valor):
        posicao = chave % self.__capacidade
        novo = No(chave, valor)
        novo.proximo = self.__buckets[posicao]
        self.__buckets[posicao] = novo

    def put(self, chave, valor):
        no = self.__buscar(chave)
        if no is not None:
            no.valor = valor
            return

        self.__inserir_no_inicio(chave, valor)
        self.__tamanho += 1

        if self.__tamanho / self.__capacidade > 0.7:
            self.__rehash()

    def get(self, chave):
        no = self.__buscar(chave)
        if no is None:
            return None
        return no.valor

    def __rehash(self):
        antigos = self.__buckets
        self.__capacidade = self.__capacidade * 2
        self.__buckets = [None] * self.__capacidade

        for primeiro in antigos:
            atual = primeiro
            while atual is not None:
                self.__inserir_no_inicio(atual.chave, atual.valor)
                atual = atual.proximo


class NoSubproblema:
    def __init__(self, valor):
        self.valor = valor
        self.resultado = None
        self.repetido = False
        self.filhos = []


def min_coins(valor, moedas, vistos, contagem):
    contagem['chamadas'] += 1
    vistos.put(valor, True)

    if valor == 0:
        return 0

    melhor = -1
    for moeda in moedas:
        if moeda <= valor:
            resultado = min_coins(valor - moeda, moedas, vistos, contagem)
            if resultado != -1 and (melhor == -1 or resultado + 1 < melhor):
                melhor = resultado + 1

    return melhor


def min_coins_memo(valor, moedas, memo, contagem):
    contagem['chamadas'] += 1
    no = NoSubproblema(valor)

    guardado = memo.get(valor)
    if guardado is not None:
        no.resultado = guardado
        no.repetido = True
        return no

    if valor == 0:
        no.resultado = 0
    else:
        no.resultado = -1
        for moeda in moedas:
            if moeda <= valor:
                filho = min_coins_memo(valor - moeda, moedas, memo, contagem)
                no.filhos.append(filho)
                if filho.resultado != -1 and (no.resultado == -1 or filho.resultado + 1 < no.resultado):
                    no.resultado = filho.resultado + 1

    memo.put(valor, no.resultado)
    return no


def imprimir_arvore(no, nivel):
    marca = ''
    if no.repetido:
        marca = '  (resposta vinda do memo)'
    print(f'{"    " * nivel}valor={no.valor} -> {no.resultado}{marca}')
    for filho in no.filhos:
        imprimir_arvore(filho, nivel + 1)


def buscar_estado(no, valor, contagem):
    contagem['visitados'] += 1
    if no.valor == valor:
        return no

    for filho in no.filhos:
        achado = buscar_estado(filho, valor, contagem)
        if achado is not None:
            return achado
    return None


print('=== Parte 1: corretude (puro x memo) ===')
print(f'{"moedas":<12}{"valor":<8}{"esperado":<10}{"puro":<8}{"memo":<8}')
print('-' * 46)
casos = [
    ([1, 3, 4], 6, 2),
    ([1, 2, 5], 11, 3),
    ([2], 3, -1),
    ([1, 2, 5], 0, 0),
    ([5, 10], 25, 3),
]
for moedas, valor, esperado in casos:
    puro = min_coins(valor, moedas, HashTableChained(), {'chamadas': 0})
    memo = min_coins_memo(valor, moedas, HashTableChained(), {'chamadas': 0}).resultado
    print(f'{str(moedas):<12}{valor:<8}{esperado:<10}{puro:<8}{memo:<8}')

print()
print('=== Parte 2: chamadas recursivas, moedas [1, 2, 5] ===')
print(f'{"valor":<8}{"puro":<12}{"razão":<8}{"distintos":<11}{"memo":<8}{"distintos":<11}{"iguais":<8}')
print('-' * 66)
moedas = [1, 2, 5]
anterior = None
for valor in [5, 10, 15, 20, 25, 30]:
    vistos = HashTableChained()
    contagem_puro = {'chamadas': 0}
    resultado_puro = min_coins(valor, moedas, vistos, contagem_puro)

    memo = HashTableChained()
    contagem_memo = {'chamadas': 0}
    resultado_memo = min_coins_memo(valor, moedas, memo, contagem_memo).resultado

    razao = '-'
    if anterior is not None:
        razao = f'{contagem_puro["chamadas"] / anterior:.1f}'
    anterior = contagem_puro['chamadas']
    print(f'{valor:<8}{contagem_puro["chamadas"]:<12}{razao:<8}{len(vistos):<11}{contagem_memo["chamadas"]:<8}{len(memo):<11}{str(resultado_puro == resultado_memo):<8}')

print()
print('=== Parte 3: custo da versão com memo, moedas [1, 2, 5] ===')
print(f'{"valor":<8}{"chamadas":<10}{"estados":<9}{"valor x moedas":<16}')
print('-' * 43)
for valor in [100, 200, 400, 800]:
    memo = HashTableChained()
    contagem = {'chamadas': 0}
    min_coins_memo(valor, moedas, memo, contagem)
    print(f'{valor:<8}{contagem["chamadas"]:<10}{len(memo):<9}{valor * len(moedas):<16}')

print()
print('=== Parte 4: árvore de subproblemas, moedas [1, 3, 4], valor 6 ===')
raiz = min_coins_memo(6, [1, 3, 4], HashTableChained(), {'chamadas': 0})
imprimir_arvore(raiz, 0)

print()
print('=== Parte 5: busca na árvore, moedas [1, 2, 5] ===')
print(f'{"valor":<8}{"nós":<8}{"estado valor-1":<16}{"visitados":<11}{"estado -1":<11}{"visitados":<10}')
print('-' * 64)
for valor in [100, 200, 400]:
    contagem = {'chamadas': 0}
    raiz = min_coins_memo(valor, moedas, HashTableChained(), contagem)

    perto = {'visitados': 0}
    buscar_estado(raiz, valor - 1, perto)
    ausente = {'visitados': 0}
    achado = buscar_estado(raiz, -1, ausente)
    print(f'{valor:<8}{contagem["chamadas"]:<8}{valor - 1:<16}{perto["visitados"]:<11}{str(achado):<11}{ausente["visitados"]:<10}')