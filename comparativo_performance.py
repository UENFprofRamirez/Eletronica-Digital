import numpy as np
import time

# Configuração do tamanho da matriz (ex: 1000x1000)
rows = 1000
cols = 1000
threshold = 0.5

# Criando uma matriz com valores aleatórios entre 0 e 1
data = np.random.rand(rows, cols)

print(f"Comparando performance em uma matriz de {rows}x{cols} ({rows*cols} elementos)\n")

# --- Abordagem 1: Loops Aninhados (Lento) ---
start_time = time.time()
count_loop = 0
for i in range(rows):
    for j in range(cols):
        if data[i, j] > threshold:
            count_loop += 1
end_time = time.time()
time_loop = end_time - start_time
print(f"1. Loops Aninhados:")
print(f"   - Resultado: {count_loop} elementos maiores que {threshold}")
print(f"   - Tempo de execução: {time_loop:.6f} segundos")

# --- Abordagem 2: Máscara Booleana (Numpy - Rápido) ---
start_time = time.time()
# Criando a máscara e contando os valores True
mask = data > threshold
count_mask = np.sum(mask)
end_time = time.time()
time_mask = end_time - start_time
print(f"\n2. Máscara Booleana (Numpy):")
print(f"   - Resultado: {count_mask} elementos maiores que {threshold}")
print(f"   - Tempo de execução: {time_mask:.6f} segundos")

# Comparativo
print(f"\nConclusão:")
if time_mask > 0:
    speedup = time_loop / time_mask
    print(f"A abordagem com Máscara Booleana foi cerca de {speedup:.1f}x mais rápida que os loops.")
else:
    print("A operação foi tão rápida que não foi possível calcular o speedup com precisão.")
