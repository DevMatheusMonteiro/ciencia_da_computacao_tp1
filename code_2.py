import time

def read_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f]
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {file_path}")
        return []
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        return []

def extract_number(text):
    return int(text.replace(".log", ""))

def measure_time(func, *args, **kwargs):
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    return result, f"{end - start:.6f}"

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
    for _ in range(len(stack) - 1, 0, -1):
        stack_pop(stack)
    return stack_peak(stack)

def stack_access_position_100(stack):
    stack = stack.copy()
    for _ in range(len(stack) - 1, 99, -1):
        stack_pop(stack)
    return stack_peak(stack)

def stack_access_position_200(stack):
    stack = stack.copy()
    for _ in range(len(stack) - 1, 199, -1):
        stack_pop(stack)
    return stack_peak(stack)

def stack_access_position_300(stack):
    stack = stack.copy()
    for _ in range(len(stack) - 1, 299, -1):
        stack_pop(stack)
    return stack_peak(stack)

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
    for _ in range(0, 99):
        dequeue(queue)
    return queue_peak(queue)

def queue_access_position_200(queue):
    queue = queue.copy()
    for _ in range(0, 199):
        dequeue(queue)
    return queue_peak(queue)

def queue_access_position_300(queue):
    queue = queue.copy()
    for _ in range(0, 299):
        dequeue(queue)
    return queue_peak(queue)

def queue_access_last(queue):
    queue = queue.copy()
    for _ in range(0, len(queue) - 1):
        dequeue(queue)
    return queue_peak(queue)

arr = read_file("listando_arquivos.txt")
print("===Tempo de execução para construção das estruturas de dados=====\n")
hashtable, t_build_hashtable = measure_time(build_hashtable, arr)
print(f"Hash Table: {t_build_hashtable}")
stack, t_build_stack = measure_time(build_stack, arr)
print(f"Pilha: {t_build_stack}")
queue, t_build_queue = measure_time(build_queue, arr)
print(f"Fila: {t_build_queue}")
print("\n===================================================")
print("\n===Tempo de execução para acesso a dados=====\n")
print("====Posições a serem acessadas: 1, 100, 200, 300 e última posição====\n")
print("===Hash Table===\n")
hashtable_1, t_access_1_hashtable = measure_time(hashtable_get, hashtable, 0)
print(f"Posição 1: {hashtable_1} - Tempo de execução: {t_access_1_hashtable}")
hashtable_100, t_access_100_hashtable = measure_time(hashtable_get, hashtable, 99)
print(f"Posição 100: {hashtable_100} - Tempo de execução: {t_access_100_hashtable}")
hashtable_200, t_access_200_hashtable = measure_time(hashtable_get, hashtable, 199)
print(f"Posição 200: {hashtable_200} - Tempo de execução: {t_access_200_hashtable}")
hashtable_300, t_access_300_hashtable = measure_time(hashtable_get, hashtable, 299)
print(f"Posição 300: {hashtable_300} - Tempo de execução: {t_access_300_hashtable}")
hashtable_last, t_access_last_hashtable = measure_time(hashtable_get, hashtable, len(hashtable) - 1)
print(f"Última: {hashtable_last} - Tempo de execução: {t_access_last_hashtable}")
print("\n==================")
print("===Pilha===\n")
stack_1, t_access_1_stack = measure_time(stack_access_position_1, stack)
print(f"Posição 1: {stack_1} - Tempo de execução: {t_access_1_stack}")
stack_100, t_access_100_stack = measure_time(stack_access_position_100, stack)
print(f"Posição 100: {stack_100} - Tempo de execução: {t_access_100_stack}")
stack_200, t_access_200_stack = measure_time(stack_access_position_200, stack)
print(f"Posição 200: {stack_200} - Tempo de execução: {t_access_200_stack}")
stack_300, t_access_300_stack = measure_time(stack_access_position_300, stack)
print(f"Posição 300: {stack_300} - Tempo de execução: {t_access_300_stack}")
stack_last, t_access_last_stack = measure_time(stack_peak, stack)
print(f"Última {stack_last} - Tempo de execução: {t_access_last_stack}")
print("\n==================")
print("===Fila===\n")
queue_1, t_access_1_queue = measure_time(queue_peak, queue)
print(f"Posição 1: {queue_1} - Tempo de execução: {t_access_1_queue}")
queue_100, t_access_100_queue = measure_time(queue_access_position_100, queue)
print(f"Posição 100: {queue_100} - Tempo de execução: {t_access_100_queue}")
queue_200, t_access_200_queue = measure_time(queue_access_position_200, queue)
print(f"Posição 200: {queue_200} - Tempo de execução: {t_access_200_queue}")
queue_300, t_access_300_queue = measure_time(queue_access_position_300, queue)
print(f"Posição 300: {queue_300} - Tempo de execução: {t_access_300_queue}")
queue_last, t_access_last_queue = measure_time(queue_access_last, queue)
print(f"Última {queue_last} - Tempo de execução: {t_access_last_queue}")
print("\n==================")

print("\n===================================================")
print("\n===Tempo de execução para inserção e remoção=====\n")

print("===Hash Table===\n")
_, t_hashtable_insertion = measure_time(hashtable_insert, hashtable, 501, 501)
print(f"Tempo de execução inserção: {t_hashtable_insertion}")
_, t_hashtable_remove = measure_time(hashtable_remove, hashtable, 0)
print(f"Tempo de execução remoção: {t_hashtable_remove}")
print("\n==================")
print("===Pilha===\n")
_, t_stack_insertion = measure_time(stack_push, stack, 501)
print(f"Tempo de execução inserção: {t_stack_insertion}")
_, t_stack_remove = measure_time(stack_pop, stack)
print(f"Tempo de execução remoção: {t_stack_remove}")
print("\n==================")
print("===Fila===\n")
_, t_queue_insertion = measure_time(enqueue, queue, 501)
print(f"Tempo de execução inserção: {t_queue_insertion}")
_, t_queue_remove = measure_time(dequeue, queue)
print(f"Tempo de execução remoção: {t_queue_remove}")
print("\n==================")
