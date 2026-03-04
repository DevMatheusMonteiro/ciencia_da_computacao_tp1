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

def measure_time(sort_func, arr):
    start = time.perf_counter()
    result = sort_func(arr)
    end = time.perf_counter()
    return result, f"{end - start:.6f}"

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if extract_number(arr[j]) > extract_number(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        minor = i
        for j in range(i + 1, n):
            if extract_number(arr[j]) < extract_number(arr[minor]):
                minor = j
        arr[i], arr[minor] = arr[minor], arr[i]
    return arr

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


input_file = "listando_arquivos.txt"
log_file = "tempo_execucao.txt"
arr = read_file(input_file)
with open(log_file, "w") as w:
    w.write("Resultado do Tempo de Execução dos Algoritmos de Ordenação\n")
    w.write("----------------------------------------------------\n\n")
    _, t_bubble = measure_time(bubble_sort, arr)
    w.write(f"Tempo de execução Bubble Sort: {t_bubble}\n")
    _,t_selection = measure_time(selection_sort, arr)
    w.write(f"Tempo de execução Selection Sort: {t_selection}\n")
    _, t_insertion = measure_time(insertion_sort, arr)
    w.write(f"Tempo de execução Insertion Sort: {t_insertion}")
print(f"Ordenação completa! Resultados salvos em {log_file}")
