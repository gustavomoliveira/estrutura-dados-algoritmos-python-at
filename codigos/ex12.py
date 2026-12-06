import random

PRECEDENCIA = {'NOT': 3, 'AND': 2, 'OR': 1}
SIMBOLOS = ('AND', 'OR', 'NOT', '(', ')')

DOCUMENTOS = [
    'Hash tables resolvem colisões com listas encadeadas e mantêm a busca em tempo médio constante.',
    'Pilhas e filas são estruturas lineares: a pilha segue LIFO e a fila segue FIFO.',
    'A árvore binária de busca mantém as chaves ordenadas e permite busca binária por chave.',
    'O QuickSort ordena por partição e o QuickSelect encontra o k-ésimo elemento sem ordenar tudo.',
    'Listas encadeadas inserem e removem no início em tempo constante, mas a busca é linear.',
    'A programação dinâmica guarda subproblemas em uma hash table para evitar chamadas repetidas.',
    'A fila percorre a árvore em largura e a pilha ajuda a avaliar expressões pós-fixas.',
    'A busca em hash table é constante na média, e a busca em lista é linear.',
]


class ErroConsulta(Exception):
    pass


def calcular_hash(chave):
    if isinstance(chave, int):
        return chave

    valor = 0
    for letra in chave:
        valor = valor * 31 + ord(letra)
    return valor


class NoHash:
    def __init__(self, chave, valor):
        self.chave = chave
        self.valor = valor
        self.proximo = None


class HashTableChained:
    def __init__(self):
        self.__capacidade = 10
        self.__tamanho = 0
        self.comparacoes = 0
        self.__buckets = [None] * self.__capacidade

    def __len__(self):
        return self.__tamanho

    def __inserir_no_inicio(self, chave, valor):
        posicao = calcular_hash(chave) % self.__capacidade
        novo = NoHash(chave, valor)
        novo.proximo = self.__buckets[posicao]
        self.__buckets[posicao] = novo

    def put(self, chave, valor):
        self.__inserir_no_inicio(chave, valor)
        self.__tamanho += 1

        if self.__tamanho / self.__capacidade > 0.7:
            self.__rehash()

    def get(self, chave):
        atual = self.__buckets[calcular_hash(chave) % self.__capacidade]
        while atual is not None:
            self.comparacoes += 1
            if atual.chave == chave:
                return atual.valor
            atual = atual.proximo
        return None

    def __rehash(self):
        antigos = self.__buckets
        self.__capacidade = self.__capacidade * 2
        self.__buckets = [None] * self.__capacidade

        for primeiro in antigos:
            atual = primeiro
            while atual is not None:
                self.__inserir_no_inicio(atual.chave, atual.valor)
                atual = atual.proximo


class Stack:
    def __init__(self, capacidade):
        self.__itens = [None] * capacidade
        self.__tamanho = 0

    def __len__(self):
        return self.__tamanho

    def esta_vazia(self):
        return self.__tamanho == 0

    def empilhar(self, valor):
        self.__itens[self.__tamanho] = valor
        self.__tamanho += 1

    def desempilhar(self):
        self.__tamanho -= 1
        return self.__itens[self.__tamanho]

    def topo(self):
        return self.__itens[self.__tamanho - 1]


class Queue:
    def __init__(self, capacidade):
        self.__capacidade = capacidade
        self.__itens = [None] * capacidade
        self.__inicio = 0
        self.__fim = 0
        self.__tamanho = 0

    def esta_vazia(self):
        return self.__tamanho == 0

    def enfileirar(self, valor):
        self.__itens[self.__fim] = valor
        self.__fim = (self.__fim + 1) % self.__capacidade
        self.__tamanho += 1

    def desenfileirar(self):
        valor = self.__itens[self.__inicio]
        self.__inicio = (self.__inicio + 1) % self.__capacidade
        self.__tamanho -= 1
        return valor


class NoLista:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def insert_last(self, value):
        novo = NoLista(value)
        if self.inicio is None:
            self.inicio = novo
        else:
            self.fim.next = novo
        self.fim = novo

    def valores(self):
        resultado = []
        atual = self.inicio
        while atual is not None:
            resultado.append(atual.value)
            atual = atual.next
        return resultado


class NoArvore:
    def __init__(self, chave):
        self.chave = chave
        self.esquerda = None
        self.direita = None


class BinarySearchTree:
    def __init__(self):
        self.raiz = None
        self.tamanho = 0
        self.comparacoes = 0

    def inserir(self, chave):
        novo = NoArvore(chave)
        self.tamanho += 1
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
                return True
            if chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita
        return False

    def percorrer_em_ordem(self, no, resultado):
        if no is not None:
            self.percorrer_em_ordem(no.esquerda, resultado)
            resultado.append(no.chave)
            self.percorrer_em_ordem(no.direita, resultado)

    def em_ordem(self):
        resultado = []
        self.percorrer_em_ordem(self.raiz, resultado)
        return resultado


def trocar(lista, i, j, contagem):
    if i != j:
        lista[i], lista[j] = lista[j], lista[i]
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


def ordenar(lista, inicio, fim, contagem):
    if inicio >= fim:
        return

    trocar(lista, (inicio + fim) // 2, fim, contagem)
    posicao_pivo = particionar(lista, inicio, fim, contagem)
    ordenar(lista, inicio, posicao_pivo - 1, contagem)
    ordenar(lista, posicao_pivo + 1, fim, contagem)


def tokenizar(texto):
    termos = []
    atual = ''
    for letra in texto.lower() + ' ':
        if letra.isalnum():
            atual += letra
        elif atual != '':
            termos.append(atual)
            atual = ''
    return termos


def tokenizar_consulta(texto):
    texto = texto.replace('(', ' ( ').replace(')', ' ) ')
    tokens = []
    for palavra in texto.split():
        if palavra in SIMBOLOS:
            tokens.append(palavra)
        else:
            tokens += tokenizar(palavra)
    return tokens


def converter(tokens):
    pilha = Stack(len(tokens))
    saida = []

    for token in tokens:
        if token == '(' or token == 'NOT':
            pilha.empilhar(token)
        elif token == ')':
            while not pilha.esta_vazia() and pilha.topo() != '(':
                saida.append(pilha.desempilhar())
            if pilha.esta_vazia():
                raise ErroConsulta('parêntese ")" sem "(" correspondente')
            pilha.desempilhar()
        elif token == 'AND' or token == 'OR':
            while not pilha.esta_vazia() and pilha.topo() != '(' and PRECEDENCIA[pilha.topo()] >= PRECEDENCIA[token]:
                saida.append(pilha.desempilhar())
            pilha.empilhar(token)
        else:
            saida.append(token)

    while not pilha.esta_vazia():
        topo = pilha.desempilhar()
        if topo == '(':
            raise ErroConsulta('parêntese "(" sem ")" correspondente')
        saida.append(topo)
    return saida


def distancia(a, b, i, j, memo, contagem):
    contagem['chamadas'] += 1
    chave = i * (len(b) + 1) + j

    guardado = memo.get(chave)
    if guardado is not None:
        return guardado

    if i == len(a):
        resultado = len(b) - j
    elif j == len(b):
        resultado = len(a) - i
    elif a[i] == b[j]:
        resultado = distancia(a, b, i + 1, j + 1, memo, contagem)
    else:
        apagar = distancia(a, b, i + 1, j, memo, contagem)
        inserir = distancia(a, b, i, j + 1, memo, contagem)
        substituir = distancia(a, b, i + 1, j + 1, memo, contagem)
        resultado = 1 + min(apagar, inserir, substituir)

    memo.put(chave, resultado)
    return resultado


def diagnostico(arvore):
    niveis = []
    if arvore.raiz is None:
        return niveis

    fila = Queue(arvore.tamanho)
    fila.enfileirar((arvore.raiz, 0))
    while not fila.esta_vazia():
        no, nivel = fila.desenfileirar()
        if nivel == len(niveis):
            niveis.append([])
        niveis[nivel].append(no.chave)
        if no.esquerda is not None:
            fila.enfileirar((no.esquerda, nivel + 1))
        if no.direita is not None:
            fila.enfileirar((no.direita, nivel + 1))
    return niveis


def inserir_balanceada(arvore, termos, inicio, fim):
    if inicio > fim:
        return

    meio = (inicio + fim) // 2
    arvore.inserir(termos[meio])
    inserir_balanceada(arvore, termos, inicio, meio - 1)
    inserir_balanceada(arvore, termos, meio + 1, fim)


class Motor:
    def __init__(self, documentos):
        self.total = len(documentos)
        self.tokens = 0
        self.passos = 0
        self.tabela = HashTableChained()
        self.arvore = BinarySearchTree()

        for doc_id, texto in enumerate(documentos):
            for posicao, termo in enumerate(tokenizar(texto)):
                self.tokens += 1
                ocorrencias = self.tabela.get(termo)
                if ocorrencias is None:
                    ocorrencias = SinglyLinkedList()
                    self.tabela.put(termo, ocorrencias)
                    self.arvore.inserir(termo)

                if ocorrencias.fim is not None and ocorrencias.fim.value[0] == doc_id:
                    ocorrencias.fim.value[1].append(posicao)
                else:
                    ocorrencias.insert_last((doc_id, [posicao]))

    def ocorrencias(self, termo):
        lista = self.tabela.get(termo)
        if lista is None:
            return []
        return lista.valores()

    def docs(self, termo):
        return [doc_id for doc_id, _ in self.ocorrencias(termo)]

    def fundir(self, a, b, so_a, ambos, so_b):
        resultado = []
        i = 0
        j = 0
        while i < len(a) and j < len(b):
            self.passos += 1
            if a[i] == b[j]:
                if ambos:
                    resultado.append(a[i])
                i += 1
                j += 1
            elif a[i] < b[j]:
                if so_a:
                    resultado.append(a[i])
                i += 1
            else:
                if so_b:
                    resultado.append(b[j])
                j += 1
        if so_a:
            resultado += a[i:]
        if so_b:
            resultado += b[j:]
        return resultado

    def avaliar(self, posfixa):
        pilha = Stack(len(posfixa))

        for token in posfixa:
            if token == 'NOT':
                if len(pilha) < 1:
                    raise ErroConsulta('NOT não tem operando')
                pilha.empilhar(
                    self.fundir(list(range(self.total)), pilha.desempilhar(), so_a=True, ambos=False, so_b=False))
            elif token == 'AND' or token == 'OR':
                if len(pilha) < 2:
                    raise ErroConsulta(f'{token} não tem operandos suficientes')
                direita = pilha.desempilhar()
                esquerda = pilha.desempilhar()
                if token == 'AND':
                    pilha.empilhar(self.fundir(esquerda, direita, so_a=False, ambos=True, so_b=False))
                else:
                    pilha.empilhar(self.fundir(esquerda, direita, so_a=True, ambos=True, so_b=True))
            else:
                pilha.empilhar(self.docs(token))

        if len(pilha) != 1:
            raise ErroConsulta(f'a consulta termina com {len(pilha)} resultados na pilha, e deveria terminar com 1')
        return pilha.desempilhar()

    def ranquear(self, resultado, termos):
        pontos = [0] * self.total
        for termo in termos:
            for doc_id, posicoes in self.ocorrencias(termo):
                pontos[doc_id] += 10 * len(posicoes) + max(0, 10 - posicoes[0])

        pares = [(-pontos[doc_id], doc_id) for doc_id in resultado]
        contagem = {'comparacoes': 0, 'copias': 0}
        ordenar(pares, 0, len(pares) - 1, contagem)
        ranking = [(doc_id, -negativo) for negativo, doc_id in pares]
        return ranking, contagem['comparacoes'], contagem['copias']

    def consultar(self, texto):
        tokens = tokenizar_consulta(texto)
        posfixa = converter(tokens)
        resultado = self.avaliar(posfixa)

        termos = [token for token in tokens if token not in SIMBOLOS]
        ausentes = [termo for termo in termos if self.tabela.get(termo) is None]
        ranking, comparacoes, copias = self.ranquear(resultado, termos)
        return {
            'posfixa': posfixa,
            'resultado': resultado,
            'ausentes': ausentes,
            'ranking': ranking,
            'comparacoes': comparacoes,
            'copias': copias,
        }

    def sugerir(self, termo, podar):
        contagem = {'chamadas': 0}
        melhor = None
        melhor_distancia = float('inf')

        for candidato in self.arvore.em_ordem():
            if podar and abs(len(candidato) - len(termo)) >= melhor_distancia:
                continue
            d = distancia(termo, candidato, 0, 0, HashTableChained(), contagem)
            if d < melhor_distancia:
                melhor = candidato
                melhor_distancia = d
        return melhor, melhor_distancia, contagem['chamadas']


def gerar_corpus(n_docs):
    random.seed(42)
    vocabulario = []
    for _ in range(300):
        palavra = ''
        for _ in range(random.randint(4, 8)):
            palavra += random.choice('abcdefghijklmnopqrstuvwxyz')
        vocabulario.append(palavra)

    documentos = []
    for _ in range(n_docs):
        documentos.append(' '.join(random.choice(vocabulario) for _ in range(40)))
    return vocabulario, documentos


def docs_com(conjuntos, termo):
    return {doc_id for doc_id, termos in enumerate(conjuntos) if termo in termos}


def formatar(ocorrencias):
    return '  '.join(f'{doc_id}:{posicoes}' for doc_id, posicoes in ocorrencias)


print('=== Exercício 12 – Motor de indexação e consulta ===')
print()

print('--- Parte 1 - Tokenização e índice invertido ---')
print()
print(f'Documento 0: {DOCUMENTOS[0]}')
print(f'Termos:      {tokenizar(DOCUMENTOS[0])}')
print()

motor = Motor(DOCUMENTOS)
print(f'Documentos: {motor.total}  Tokens: {motor.tokens}  Termos distintos: {len(motor.tabela)}')
print(f'Comparações na hash table: {motor.tabela.comparacoes}  Comparações na BST: {motor.arvore.comparacoes}')
print()

print('Listagem ordenada (in-order da BST), 12 primeiros termos: termo  doc:posições')
for termo in motor.arvore.em_ordem()[:12]:
    print(f'{termo:<14}{formatar(motor.ocorrencias(termo))}')
print()

for termo in ['fila', 'matriz']:
    motor.arvore.comparacoes = 0
    achou = motor.arvore.buscar(termo)
    print(f'buscar({termo!r}) na BST: {achou}  comparações: {motor.arvore.comparacoes}')
print(f'ocorrências de "busca" na hash table: {formatar(motor.ocorrencias("busca"))}')
print()

print('--- Parte 2 - Diagnóstico da BST em largura (com Queue) ---')
print()

niveis = diagnostico(motor.arvore)
total = motor.arvore.tamanho
print(f'{"Nível":<8}{"Termos":<9}{"Máx. (2^nível)":<16}{"Primeiros termos"}')
print('-' * 80)
for nivel, termos_do_nivel in enumerate(niveis):
    mostrar = ', '.join(termos_do_nivel[:5])
    if len(termos_do_nivel) > 5:
        mostrar += ', ...'
    print(f'{nivel:<8}{len(termos_do_nivel):<9}{2 ** nivel:<16}{mostrar}')
print(f'Níveis: {len(niveis)}  Mínimo possível para {total} termos: {total.bit_length()}')
print()

print('--- Parte 3 - Consultas booleanas e ranking ---')
print()

conjuntos = [set(tokenizar(texto)) for texto in DOCUMENTOS]
todos = set(range(len(DOCUMENTOS)))
com = {termo: docs_com(conjuntos, termo) for termo in ['busca', 'linear', 'fila', 'pilha', 'hash', 'lista', 'ordena']}
casos = [
    ('busca AND linear', com['busca'] & com['linear']),
    ('fila OR pilha', com['fila'] | com['pilha']),
    ('hash AND (lista OR fila)', com['hash'] & (com['lista'] | com['fila'])),
    ('NOT busca', todos - com['busca']),
    ('busca OR fila AND pilha', com['busca'] | (com['fila'] & com['pilha'])),
    ('NOT hash AND busca', (todos - com['hash']) & com['busca']),
    ('(busca OR ordena) AND NOT hash', (com['busca'] | com['ordena']) - com['hash']),
    ('NOT (fila OR pilha)', todos - (com['fila'] | com['pilha'])),
]

for texto, esperado in casos:
    r = motor.consultar(texto)
    ranking = ', '.join(f'doc {doc_id} ({pontos})' for doc_id, pontos in r['ranking'])
    print(f'Consulta:  {texto}')
    print(f'Pós-fixa:  {" ".join(r["posfixa"])}')
    print(f'Resultado: {r["resultado"]}  Esperado: {sorted(esperado)}  Confere: {r["resultado"] == sorted(esperado)}')
    print(f'Ranking:   {ranking}  [QuickSort: {r["comparacoes"]} comparações, {r["copias"]} cópias]')
    print()

print('--- Parte 4 - Entradas inválidas e termos ausentes ---')
print()

print(f'{"Consulta":<24}{"Resultado"}')
print('-' * 90)
for texto in ['(busca AND linear', 'busca AND linear)', 'busca AND', 'busca linear', 'NOT', '()', '']:
    try:
        motor.consultar(texto)
        descricao = 'aceita'
    except ErroConsulta as erro:
        descricao = f'ErroConsulta: {erro}'
    print(f'{texto!r:<24}{descricao}')
print()

for texto in ['arvore AND busca', 'colizoes OR fila']:
    r = motor.consultar(texto)
    print(f'Consulta: {texto}  Resultado: {r["resultado"]}')
    for termo in r['ausentes']:
        sugestao, dist, chamadas = motor.sugerir(termo, False)
        print(f'  termo ausente {termo!r}: sugestão {sugestao!r} (distância {dist}, {chamadas} chamadas recursivas)')
print()

print('--- Parte 5 - Custos em corpora maiores (300 palavras possíveis, 40 por documento) ---')
print()

tamanhos = [100, 200, 400, 800]
corpora = {}
for n in tamanhos:
    vocabulario, documentos = gerar_corpus(n)
    corpora[n] = (vocabulario, documentos, Motor(documentos))

print('Indexação')
print(f'{"Docs":<8}{"Tokens":<10}{"Termos":<9}{"Comp. hash":<13}{"Hash/token":<12}{"Comp. BST":<12}{"Níveis BST"}')
print('-' * 72)
for n in tamanhos:
    grande = corpora[n][2]
    print(
        f'{n:<8}'
        f'{grande.tokens:<10}'
        f'{len(grande.tabela):<9}'
        f'{grande.tabela.comparacoes:<13}'
        f'{grande.tabela.comparacoes / grande.tokens:<12.2f}'
        f'{grande.arvore.comparacoes:<12}'
        f'{len(diagnostico(grande.arvore))}'
    )
print()

print('Consulta "(a OR b) AND NOT c", ranking e sugestão')
print(
    f'{"Docs":<8}{"Passos":<9}{"Passos/doc":<12}{"Result.":<9}{"Confere":<9}{"QS comp.":<10}{"QS cópias":<11}{"Sugestão (chamadas)"}')
print('-' * 80)
for n in tamanhos:
    vocabulario, documentos, grande = corpora[n]
    a, b, c = vocabulario[0], vocabulario[1], vocabulario[2]
    conjuntos_grandes = [set(tokenizar(texto)) for texto in documentos]
    esperado = (docs_com(conjuntos_grandes, a) | docs_com(conjuntos_grandes, b)) - docs_com(conjuntos_grandes, c)

    grande.passos = 0
    r = grande.consultar(f'({a} OR {b}) AND NOT {c}')
    passos = grande.passos
    _, _, chamadas = grande.sugerir(a + '9', False)
    print(
        f'{n:<8}'
        f'{passos:<9}'
        f'{passos / n:<12.2f}'
        f'{len(r["resultado"]):<9}'
        f'{str(r["resultado"] == sorted(esperado)):<9}'
        f'{r["comparacoes"]:<10}'
        f'{r["copias"]:<11}'
        f'{chamadas}'
    )
print()

print('--- Parte 6 - Duas otimizações ---')
print()

vocabulario, _, grande = corpora[800]

print('Otimização 1: poda por tamanho no sugestor de termos (800 documentos)')
print(
    f'{"Termo ausente":<16}{"Sugestão":<12}{"Dist.":<7}{"Chamadas sem poda":<20}{"Chamadas com poda":<20}{"Mesma sugestão"}')
print('-' * 90)
for k in range(3):
    termo = vocabulario[k] + '9'
    sem_poda = grande.sugerir(termo, False)
    com_poda = grande.sugerir(termo, True)
    print(
        f'{termo:<16}{sem_poda[0]:<12}{sem_poda[1]:<7}{sem_poda[2]:<20}{com_poda[2]:<20}{sem_poda[:2] == com_poda[:2]}')
print()

print('Otimização 2: BST balanceada (termos do corpus de 800 documentos)')
termos_ordenados = grande.arvore.em_ordem()
alfabetica = BinarySearchTree()
for termo in termos_ordenados:
    alfabetica.inserir(termo)
balanceada = BinarySearchTree()
inserir_balanceada(balanceada, termos_ordenados, 0, len(termos_ordenados) - 1)

print(f'{"Construção":<22}{"Termos":<9}{"Níveis":<9}{"Mínimo":<9}{"Média de comparações por busca"}')
print('-' * 80)
for nome, arvore in [('ordem de aparição', grande.arvore), ('ordem alfabética', alfabetica),
                     ('balanceada', balanceada)]:
    arvore.comparacoes = 0
    for termo in termos_ordenados:
        arvore.buscar(termo)
    print(
        f'{nome:<22}'
        f'{arvore.tamanho:<9}'
        f'{len(diagnostico(arvore)):<9}'
        f'{arvore.tamanho.bit_length():<9}'
        f'{arvore.comparacoes / len(termos_ordenados):.1f}'
    )
