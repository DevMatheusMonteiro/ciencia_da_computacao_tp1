# Análise

## Os dois códigos possuem essas funções auxiliares:

- `read_file`: para ler o arquivo .txt
- `extract_number` (esse somente no código 1): para extrair os números dos itens do array e ordenar por número nos algoritmos de ordenação
- `measure_time`: para medir o tempo de execução do programa

## Código 1

### Bubble Sort

```python
  def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if extract_number(arr[j]) > extract_number(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
```

Dentre os algoritmos de ordenação, ele é o menos eficiente e demanda mais tempo de execução.

**Complexidade Temporal:** O(N²)

### Selection Sort

```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        minor = i
        for j in range(i + 1, n):
            if extract_number(arr[j]) < extract_number(arr[minor]):
                minor = j
        arr[i], arr[minor] = arr[minor], arr[i]
    return arr
```

Mais eficiente que o Bubble Sort, requer aproximadamente a metade dos passos.
Em relação ao Insertion Sort ele é mais rápido no pior caso, mas perde em eficiência para ele nos casos médios e nos melhores casos.

**Complexidade Temporal:** O(N²)

### Insertion Sort

```python
def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        temp = arr[i]
        j = i - 1
        while j >= 0 and extract_number(temp) < extract_number(arr[j]):
            arr[j + 1] = arr[j]
            j -= 1
            arr[j + 1] = temp
    return arr
```

O melhor dos 3 em eficiência quando se trata de casos médios e melhores casos.

**Complexidade Temporal:** O(N²).

## Código 2

### Hash Table

```python
def build_hashtable(arr):
    table = {}
    for i, item in enumerate(arr):
        table[i] = item
    return table

    def hashtable_get(hashtable, index):
        return hashtable[index]

    def hashtable_insert(hashtable, index, value):
        hashtable[index] = value

    def hashtable_remove(hashtable, index):
        if index in hashtable:
            del hashtable[index]
```

- `build_hashtable`: constroi uma hashtable lendo a lista de arquivos, atribuindo os índices às chaves e para acessar os valores.
- `hashtable_get`: função para acessar conteúdo na hashtable.
- `hashtable_insert`: função para inserir item na hashtable.
- `hashtable_remove`: função para remover um item existente na hashtable.

#### Acesso e Busca

Em uma Hash Table que possui uma função hash que distribua bem os dados e evita colisões, o acesso e a busca será na maioria dos casos em um passo.

**Complexidade Temporal:** O(1).

#### Remoção e Adição

Igualmente ao acesso e busca, dependendo de uma boa função hash para que na maioria dos casos a adição e remoção seja feita em apenas 1 passo.

**Complexidade Temporal:** O(1).

### Pilha (Stack)

```python
def build_stack(arr):
    stack = []
    for item in arr:
        stack.append(item)
    return stack

def stack_peak(stack):
    return stack[-1]

def stack_push(stack, item):
    stack.append(item)

def stack_pop(stack):
    return stack.pop()

def stack_access_position_1(stack):
    stack = stack.copy()
    for * in range(len(stack) - 1, 0, -1):
        stack_pop(stack)
    return stack_peak(stack)

def stack_access_position_100(stack):
    stack = stack.copy()
    for * in range(len(stack) - 1, 99, -1):
        stack_pop(stack)
    return stack_peak(stack)

def stack_access_position_200(stack):
    stack = stack.copy()
    for * in range(len(stack) - 1, 199, -1):
        stack_pop(stack)
    return stack_peak(stack)

def stack_access_position_300(stack):
    stack = stack.copy()
    for * in range(len(stack) - 1, 299, -1):
        stack_pop(stack)
    return stack_peak(stack)
```

- `build_stack`: função para construir uma pilha lendo o array de arquivos.
- `stack_peak`: função para acessar o último conteúdo adicionado à pilha
- `stack_push`: função para adicionar item ao final da pilha (empilhar)
- `stack_pop`: função para remover o último elemento da pilha (desempilhar)
- `stack_access_position (1,100,200,300)`: função com loop para acessar posições alvo propostas no exercício.

#### Acesso e Busca

A Pilha (Stack) é um tipo de estrutura de dados abstrata. Ela abstrai a estrutura de dados Array e possui regras para inserção e acesso. Segue o modelo LIFO (Last in, First out). Nela não conseguimos acessar a posição que queremos, somente a última posição, por isso, foi utilizado de loops para acessar as posições exigidas no exercício, para ir desempilhando até chegar na posição desejada.

Pilhas são comumente usadas em dados temporários e em casos que sua abstração ajuda a compreender melhor determinados algoritmos.

Com isso, concluímos que para acessar o último elemento Pilha tem um ótimo desempenho, já para elementos no meio ou começo, sua eficiência cai bastante e não faz sentido ela ser aplicada nesses casos.

**Complexidade Temporal:** O(1) se posição é no final, O(N) se posição é no meio ou começo.

#### Remoção e Adição

Como dito anteriormente, só é possível adicionar e remover itens no final da Pilha.
Sua adição e remoção costuma ser bem eficiente se feito na extremidade final da estrutura.

**Complexidade Temporal:** O(N) no meio ou começo, O(1) no fim.

### Fila (Queue)

```python
def build_queue(arr):
    queue = []
    for item in arr:
        queue.append(item)
    return queue

def enqueue(queue, item):
    queue.append(item)

def dequeue(queue):
    return queue.pop(0)

def queue_peak(queue):
    return queue[0]

def queue_access_position_100(queue):
    queue = queue.copy()
    for * in range(0, 99):
        dequeue(queue)
    return queue_peak(queue)

def queue_access_position_200(queue):
    queue = queue.copy()
    for * in range(0, 199):
        dequeue(queue)
    return queue_peak(queue)

def queue_access_position_300(queue):
    queue = queue.copy()
    for * in range(0, 299):
        dequeue(queue)
    return queue_peak(queue)

def queue_access_last(queue):
    queue = queue.copy()
    for * in range(0, len(queue) - 1):
        dequeue(queue)
    return queue_peak(queue)
```

- `build_queue`: função para construir uma fila lendo o array de arquivos.
- `queue_peak`: função para acessar o primeiro conteúdo adicionado à fila.
- `enqueue`: função para adicionar item ao final da fila (enfileirar).
- `dequeue`: função para remover o primeiro elemento da fila (desenfileirar).
- `queue_access_position (1,100,200,300, last)`: função com loop para acessar posições alvo propostas no exercício.

#### Acesso e Busca

Igualmente a Pilha, a Fila é um tipo de dado abstrato e possui regras para acesso e inserção. Ela segue o modelo FIFO (First in, First out).
Então, para buscar dados no meio ou final da fila a eficiência cai, agora para dados no começo da fila, esse processo costuma ter uma boa performance.

**Complexidade Temporal:** O(N) no meio ou fim, O(1) no começo.

#### Remoção e Adição

A Fila só permite remover no começo e só adiciona no fim. Normalmente, essas operações costumam ser eficientes nessa estrutura de dados se seguir o que a regra pede, mas se desejar remover elementos no fim ou meio dos dados, a eficiência cai.

**Complexidade Temporal:** O(N) no meio ou fim, O(1) no começo.
