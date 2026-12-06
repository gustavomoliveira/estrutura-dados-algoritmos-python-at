class ErroDiretorio(Exception):
    pass

class NoDiretorio:
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo
        self.filhos = []

class NoLista:
    def __init__(self, valor, proximo):
        self.valor = valor
        self.proximo = proximo

class PilhaEncadeada:
    def __init__(self):
        self.topo = None
        self.operacoes = 0
        self.visitas = 0

    def push(self, valor):
        self.topo = NoLista(valor, self.topo)
        self.operacoes += 2

    def pop(self):
        self.topo = self.topo.proximo
        self.operacoes += 1

    def caminho(self):
        texto = ''
        atual = self.topo
        while atual is not None:
            self.visitas += 1
            texto = '/' + atual.valor + texto
            atual = atual.proximo
        if texto == '':
            return '/'
        return texto

class PilhaLista:
    def __init__(self):
        self.itens = []
        self.operacoes = 0
        self.visitas = 0

    def push(self, valor):
        self.itens.append(valor)
        self.operacoes += 1

    def pop(self):
        self.itens.pop()
        self.operacoes += 1

    def caminho(self):
        texto = ''
        for nome in self.itens:
            self.visitas += 1
            texto += '/' + nome
        if texto == '':
            return '/'
        return texto

def percorrer(no, pilha, resultado):
    resultado.append(pilha.caminho())
    for filho in no.filhos:
        pilha.push(filho.nome)
        percorrer(filho, pilha, resultado)
        pilha.pop()

def walk(root, pilha):
    resultado = []
    percorrer(root, pilha, resultado)
    return resultado

class DirectoryTree:
    def __init__(self):
        self.raiz = NoDiretorio('', 'dir')

    def separar(self, caminho):
        nomes = []
        for parte in caminho.split('/'):
            if parte != '':
                nomes.append(parte)
        return nomes

    def buscar_filho(self, pai, nome):
        for filho in pai.filhos:
            if filho.nome == nome:
                return filho
        return None

    def search(self, caminho):
        atual = self.raiz
        for nome in self.separar(caminho):
            atual = self.buscar_filho(atual, nome)
            if atual is None:
                return None
        return atual

    def insert(self, caminho, node_type):
        if node_type != 'dir' and node_type != 'arquivo':
            raise ErroDiretorio(f'tipo inválido: {node_type!r}')
        nomes = self.separar(caminho)
        if len(nomes) == 0:
            raise ErroDiretorio('a raiz já existe')
        pai = self.search('/' + '/'.join(nomes[:-1]))
        if pai is None:
            raise ErroDiretorio(f'o diretório pai de {caminho} não existe')
        if pai.tipo == 'arquivo':
            raise ErroDiretorio(f'o pai de {caminho} é um arquivo')
        if self.buscar_filho(pai, nomes[-1]) is not None:
            raise ErroDiretorio(f'{caminho} já existe')
        pai.filhos.append(NoDiretorio(nomes[-1], node_type))

    def delete(self, caminho):
        nomes = self.separar(caminho)
        if len(nomes) == 0:
            raise ErroDiretorio('a raiz não pode ser removida')
        pai = self.search('/' + '/'.join(nomes[:-1]))
        alvo = None
        if pai is not None:
            alvo = self.buscar_filho(pai, nomes[-1])
        if alvo is None:
            raise ErroDiretorio(f'{caminho} não existe')
        if len(alvo.filhos) > 0:
            raise ErroDiretorio(f'{caminho} tem {len(alvo.filhos)} filho(s) e não pode ser removido')
        pai.filhos.remove(alvo)

def tentar(descricao, operacao, *argumentos):
    try:
        operacao(*argumentos)
        print(f'{descricao}: ok')
    except ErroDiretorio as erro:
        print(f'{descricao}: ERRO - {erro}')


print('=== Parte 1: walk em pré-ordem ===')
arvore = DirectoryTree()
itens = [('/docs', 'dir'), ('/docs/aulas', 'dir'), ('/docs/aulas/ex7.py', 'arquivo'),
         ('/docs/notas.txt', 'arquivo'), ('/src', 'dir'), ('/src/main.py', 'arquivo'),
         ('/vazio', 'dir')]
for caminho, tipo in itens:
    arvore.insert(caminho, tipo)

pilha_encadeada = PilhaEncadeada()
pilha_lista = PilhaLista()
caminhos = walk(arvore.raiz, pilha_encadeada)
caminhos_lista = walk(arvore.raiz, pilha_lista)
for caminho in caminhos:
    print(caminho)
print(f'Mesmos caminhos nas duas pilhas: {caminhos == caminhos_lista}')
print(f'Encadeada:    push/pop = {pilha_encadeada.operacoes}, visitas do caminho = {pilha_encadeada.visitas}')
print(f'Lista Python: push/pop = {pilha_lista.operacoes}, visitas do caminho = {pilha_lista.visitas}')

print()
print('=== Parte 2: insert, search e delete com validações ===')
tentar('insert /nada/x (pai não existe)', arvore.insert, '/nada/x', 'arquivo')
tentar('insert /docs/aulas/ex7.py/x (pai é arquivo)', arvore.insert, '/docs/aulas/ex7.py/x', 'arquivo')
tentar('insert /docs (já existe)', arvore.insert, '/docs', 'dir')
tentar('insert /novo com tipo pasta', arvore.insert, '/novo', 'pasta')
tentar('insert /src/utils.py', arvore.insert, '/src/utils.py', 'arquivo')
for caminho in ['/docs/aulas', '/src/utils.py', '/src/ausente.py']:
    no = arvore.search(caminho)
    if no is None:
        print(f'search {caminho}: não encontrado')
    else:
        print(f'search {caminho}: encontrado, tipo = {no.tipo}')
tentar('delete /docs (tem filhos)', arvore.delete, '/docs')
tentar('delete / (raiz)', arvore.delete, '/')
tentar('delete /src/ausente.py', arvore.delete, '/src/ausente.py')
tentar('delete /vazio', arvore.delete, '/vazio')
tentar('delete /docs/notas.txt', arvore.delete, '/docs/notas.txt')
print('Árvore depois:', walk(arvore.raiz, PilhaEncadeada()))

print()
print('=== Parte 3: pilha encadeada contra lista Python, por formato da árvore ===')
print(f'{"Formato":<10}{"Nós":>6}{"Encad. push/pop":>17}{"Encad. visitas":>16}{"Lista push/pop":>16}{"Lista visitas":>15}')
print('-' * 80)
for n in [100, 200, 400]:
    funda = DirectoryTree()
    caminho = ''
    for i in range(n):
        caminho += f'/d{i}'
        funda.insert(caminho, 'dir')
    larga = DirectoryTree()
    for i in range(n):
        larga.insert(f'/f{i}', 'arquivo')
    for formato, arv in (('profunda', funda), ('larga', larga)):
        encadeada = PilhaEncadeada()
        lista = PilhaLista()
        walk(arv.raiz, encadeada)
        walk(arv.raiz, lista)
        print(f'{formato:<10}{n:>6}{encadeada.operacoes:>17}{encadeada.visitas:>16}{lista.operacoes:>16}{lista.visitas:>15}')