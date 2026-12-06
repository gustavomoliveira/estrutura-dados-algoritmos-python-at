class ErroOverflow(Exception):
    pass


class ErroUnderflow(Exception):
    pass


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

    def conteudo(self):
        resultado = []
        for i in range(self.__tamanho):
            resultado.append(self.__itens[(self.__inicio + i) % self.__capacidade])
        return resultado


class NoArvore:
    def __init__(self, chave, ordem, fila, tempo):
        self.chave = chave
        self.ordem = ordem
        self.fila = fila
        self.tempo = tempo
        self.esquerda = None
        self.direita = None


class BinarySearchTree:
    def __init__(self):
        self.raiz = None
        self.comparacoes = 0

    def inserir(self, chave, ordem, fila, tempo):
        novo = NoArvore(chave, ordem, fila, tempo)
        if self.raiz is None:
            self.raiz = novo
            return

        atual = self.raiz
        while True:
            self.comparacoes += 1
            if chave < atual.chave:
                if atual.esquerda is None:
                    atual.esquerda = novo
                    return
                atual = atual.esquerda
            else:
                if atual.direita is None:
                    atual.direita = novo
                    return
                atual = atual.direita

    def buscar(self, chave):
        atual = self.raiz
        while atual is not None:
            self.comparacoes += 1
            if chave == atual.chave:
                return atual
            if chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita
        return None

    def percorrer_em_ordem(self, no, resultado):
        if no is not None:
            self.percorrer_em_ordem(no.esquerda, resultado)
            resultado.append(no)
            self.percorrer_em_ordem(no.direita, resultado)

    def em_ordem(self):
        resultado = []
        self.percorrer_em_ordem(self.raiz, resultado)
        return resultado


def simular(eventos, capacidade):
    filas = {letra: Queue(capacidade) for letra in 'ABCD'}
    contadores = {letra: 0 for letra in 'ABCD'}
    arvore = BinarySearchTree()
    logs = []
    atendidos = 0

    for tempo, evento in enumerate(eventos, start=1):
        if not evento.isalpha():
            texto = ''
            for letra, fila in filas.items():
                texto += f'  {letra}={fila.conteudo()}'
            logs.append(f't={tempo}: snapshot{texto}')
            continue

        letra = evento.upper()
        if evento.islower():
            cliente = f'{letra}{contadores[letra] + 1}'
            try:
                filas[letra].enfileirar(cliente)
                contadores[letra] += 1
                logs.append(f't={tempo}: {cliente} entrou na fila {letra}')
            except ErroOverflow as erro:
                logs.append(f't={tempo}: ERRO em {evento!r}: {erro} (fila {letra}), {cliente} recusado')
        else:
            try:
                cliente = filas[letra].desenfileirar()
                atendidos += 1
                arvore.inserir(cliente, atendidos, letra, tempo)
                logs.append(f't={tempo}: {cliente} saiu da fila {letra} (atendimento nº {atendidos})')
            except ErroUnderflow as erro:
                logs.append(f't={tempo}: ERRO em {evento!r}: {erro} (fila {letra})')

    return logs, arvore


print('=== Parte 1: simulação com capacidade 2 por fila ===')
print()

eventos = 'aaabA#aBBcC#'
print(f'Eventos: {eventos}')
print()

logs, arvore = simular(eventos, 2)
for linha in logs:
    print(linha)

print()
print('=== Parte 2: BST dos clientes atendidos ===')
print()

print(f'{"Chave":<8}{"Ordem":>7}{"Fila":>6}{"Tempo":>7}')
print('-' * 28)
for no in arvore.em_ordem():
    print(f'{no.chave:<8}{no.ordem:>7}{no.fila:>6}{no.tempo:>7}')

print()
for chave in ['B1', 'A2']:
    no = arvore.buscar(chave)
    if no is None:
        print(f'buscar({chave}) -> não encontrado (não foi atendido)')
    else:
        print(f'buscar({chave}) -> atendimento nº {no.ordem}, fila {no.fila}, tempo {no.tempo}')

print()
print('=== Parte 3: custo da BST conforme o padrão de entrada ===')
print()

print(f'{"Padrão":<26}{"Atendidos":>10}{"Comparações nas inserções":>27}{"Média por busca":>17}')
print('-' * 80)
for n in [100, 200, 400]:
    k = n // 4
    rajada = ''
    for letra in 'abcd':
        rajada += letra * k + letra.upper() * k

    padroes = [
        ('quatro filas alternadas', 'abcdABCD' * k),
        ('uma fila de cada vez', rajada),
    ]
    for nome, eventos in padroes:
        _, arvore = simular(eventos, n)
        atendidos = arvore.em_ordem()
        comparacoes_insercao = arvore.comparacoes

        arvore.comparacoes = 0
        for no in atendidos:
            arvore.buscar(no.chave)
        media = arvore.comparacoes / len(atendidos)

        print(f'{nome:<26}{len(atendidos):>10}{comparacoes_insercao:>27}{media:>17.1f}')
    print()