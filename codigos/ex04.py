import random


def calcular_hash(chave):
    if isinstance(chave, int):
        return chave

    valor = 0
    for letra in chave:
        valor = valor * 31 + ord(letra)
    return valor


class No:
    def __init__(self, chave, valor):
        self.chave = chave
        self.valor = valor
        self.proximo = None


class HashTableChained:
    def __init__(self, capacidade=10, limiar=0.7):
        self.__capacidade = capacidade
        self.__limiar = limiar
        self.__tamanho = 0
        self.comparacoes = 0
        self.__buckets = [None] * capacidade

    def __len__(self):
        return self.__tamanho

    def capacidade(self):
        return self.__capacidade

    def fator_de_carga(self):
        return self.__tamanho / self.__capacidade

    def __buscar(self, chave):
        atual = self.__buckets[calcular_hash(chave) % self.__capacidade]
        while atual is not None:
            self.comparacoes += 1
            if atual.chave == chave:
                return atual
            atual = atual.proximo
        return None

    def __inserir_no_inicio(self, chave, valor):
        posicao = calcular_hash(chave) % self.__capacidade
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

        if self.fator_de_carga() > self.__limiar:
            self.__rehash()

    def get(self, chave):
        no = self.__buscar(chave)
        if no is None:
            return None
        return no.valor

    def delete(self, chave):
        posicao = calcular_hash(chave) % self.__capacidade
        anterior = None
        atual = self.__buckets[posicao]

        while atual is not None:
            self.comparacoes += 1
            if atual.chave == chave:
                if anterior is None:
                    self.__buckets[posicao] = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                self.__tamanho -= 1
                return True
            anterior = atual
            atual = atual.proximo

        return False

    def __rehash(self):
        antigos = self.__buckets
        self.__capacidade = self.__capacidade * 2
        self.__buckets = [None] * self.__capacidade

        for primeiro in antigos:
            atual = primeiro
            while atual is not None:
                self.__inserir_no_inicio(atual.chave, atual.valor)
                atual = atual.proximo


def gerar_chaves(n):
    random.seed(42)
    return random.sample(range(n * 10), n)


def media_get(tabela, chaves):
    tabela.comparacoes = 0
    for chave in chaves:
        tabela.get(chave)
    return tabela.comparacoes / len(chaves)


print('=== Exercício 4 – HashTableChained ===')
print()

print('--- Parte 1 - Corretude e rehash ---')

tabela = HashTableChained()
esperado = {}
chaves = list(range(50)) + ['banana', 'uva', 'abacaxi', 'pera', 'manga', 'kiwi', 'melao', 'caju', 'figo', 'lima']

print(f'{"Chave que disparou":<22}{"Tamanho":<10}{"Cap. antes":<12}{"Cap. depois":<13}{"Fator antes"}')
print('-' * 66)

for chave in chaves:
    capacidade_antes = tabela.capacidade()
    valor = f'valor de {chave}'
    tabela.put(chave, valor)
    esperado[chave] = valor
    if tabela.capacidade() != capacidade_antes:
        print(f'{str(chave):<22}{len(tabela):<10}{capacidade_antes:<12}{tabela.capacidade():<13}{len(tabela) / capacidade_antes:.2f}')

print()
todas_acessiveis = True
for chave in esperado:
    if tabela.get(chave) != esperado[chave]:
        todas_acessiveis = False
print(f'Chaves inseridas: {len(esperado)}  Tamanho da tabela: {len(tabela)}  Capacidade: {tabela.capacidade()}')
print(f'Todas as chaves acessíveis após os rehashes: {todas_acessiveis}')
print()

tamanho_antes = len(tabela)
tabela.put(5, 'valor atualizado')
print(f'put(5, "valor atualizado") em chave existente: tamanho {tamanho_antes} -> {len(tabela)}  get(5) = {tabela.get(5)}')
print(f'delete(5): {tabela.delete(5)}  tamanho: {len(tabela)}  get(5) = {tabela.get(5)}')
print()

print('--- Parte 2 - Comparações e fator de carga ---')
print()
print('Capacidade fixa em 100 (rehash desligado), média de comparações por get')
print(f'{"N":<8}{"Capacidade":<12}{"Fator":<8}{"Média (existe)":<16}{"Esperado 1+fator/2":<20}{"Média (ausente)":<17}{"Esperado fator"}')
print('-' * 95)

for n in [50, 100, 200, 400, 800]:
    tabela = HashTableChained(100, 1000000)
    chaves = gerar_chaves(n)
    for chave in chaves:
        tabela.put(chave, chave)

    ausentes = []
    for i in range(n):
        ausentes.append(n * 10 + i)

    fator = tabela.fator_de_carga()
    media_existe = media_get(tabela, chaves)
    media_ausente = media_get(tabela, ausentes)
    print(f'{n:<8}{tabela.capacidade():<12}{fator:<8.2f}{media_existe:<16.2f}{1 + fator / 2:<20.2f}{media_ausente:<17.2f}{fator:.2f}')

print()
print('--- Parte 3 - Cenário adversarial ---')
print()
print('Chaves espalhadas x chaves múltiplas de 10240 (todas caem no mesmo bucket)')
print(f'{"N":<8}{"Cenário":<22}{"Capacidade":<12}{"Comp. nos put":<16}{"Média por get"}')
print('-' * 68)

for n in [100, 200, 400, 800]:
    cenarios = {
        'chaves espalhadas': gerar_chaves(n),
        'chaves que colidem': [i * 10240 for i in range(n)],
    }
    for nome, chaves in cenarios.items():
        tabela = HashTableChained()
        for chave in chaves:
            tabela.put(chave, chave)
        comparacoes_put = tabela.comparacoes

        print(f'{n:<8}{nome:<22}{tabela.capacidade():<12}{comparacoes_put:<16}{media_get(tabela, chaves):.2f}')
    print()