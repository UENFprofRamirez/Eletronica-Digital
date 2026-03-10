import numpy as np
from PIL import Image
import time

def criar_imagem_teste(tamanho=(500, 500)):
    """Cria uma imagem sintética: um quadrado branco em um fundo preto."""
    imagem = np.zeros(tamanho, dtype=np.uint8)
    imagem[150:350, 150:350] = 255
    # Adiciona um pouco de ruído controlado
    ruido = np.random.randint(0, 20, tamanho, dtype=np.uint8)
    imagem = np.clip(imagem + ruido, 0, 255).astype(np.uint8)
    return imagem

def detect_bordas_mascara_booleana(imagem, limiar=150):
    """
    MÉTODO 1: MÁSCARA BOOLEANA
    Este método usa lógica condicional (booleana) para identificar onde
    há saltos bruscos de intensidade entre pixels vizinhos.
    """
    inicio = time.time()

    # 1. Calculamos a diferença absoluta entre pixels adjacentes
    # Diferença horizontal (pixel atual vs próximo na mesma linha)
    diff_h = np.abs(imagem[:, 1:].astype(int) - imagem[:, :-1].astype(int))
    # Diferença vertical (pixel atual vs pixel na linha de baixo)
    diff_v = np.abs(imagem[1:, :].astype(int) - imagem[:-1, :].astype(int))

    # 2. Criamos as MÁSCARAS BOOLEANAS (True onde a diferença > limiar)
    mask_h = diff_h > limiar
    mask_v = diff_v > limiar

    # 3. Aplicamos a máscara para criar a imagem final
    bordas = np.zeros_like(imagem)
    bordas[:, :-1][mask_h] = 255
    bordas[:-1, :][mask_v] = 255

    fim = time.time()
    return bordas, fim - inicio

def detect_bordas_tratamento_matricial(imagem):
    """
    MÉTODO 2: TRATAMENTO MATRICIAL (CONVOLUÇÃO)
    Este método trata a imagem como uma matriz e aplica um 'kernel'
    (outra matriz menor) para extrair características (bordas).
    """
    inicio = time.time()

    # Kernel de Sobel (Matriz de detecção de bordas)
    # Ele pondera os vizinhos para suavizar ruído enquanto detecta a borda.
    kernel_h = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    kernel_v = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])

    img_f = imagem.astype(float)
    h, w = imagem.shape
    resultado = np.zeros_like(imagem)

    # Aplicação matricial via slicing (equivalente a uma convolução 3x3)
    # Gh = Kernel_H * Imagem
    gh = (kernel_h[0,0]*img_f[:-2, :-2] + kernel_h[0,1]*img_f[:-2, 1:-1] + kernel_h[0,2]*img_f[:-2, 2:] +
          kernel_h[1,0]*img_f[1:-1, :-2] + kernel_h[1,1]*img_f[1:-1, 1:-1] + kernel_h[1,2]*img_f[1:-1, 2:] +
          kernel_h[2,0]*img_f[2:, :-2] + kernel_h[2,1]*img_f[2:, 1:-1] + kernel_h[2,2]*img_f[2:, 2:])

    # Gv = Kernel_V * Imagem
    gv = (kernel_v[0,0]*img_f[:-2, :-2] + kernel_v[0,1]*img_f[:-2, 1:-1] + kernel_v[0,2]*img_f[:-2, 2:] +
          kernel_v[1,0]*img_f[1:-1, :-2] + kernel_v[1,1]*img_f[1:-1, 1:-1] + kernel_v[1,2]*img_f[1:-1, 2:] +
          kernel_v[2,0]*img_f[2:, :-2] + kernel_v[2,1]*img_f[2:, 1:-1] + kernel_v[2,2]*img_f[2:, 2:])

    # Magnitude do gradiente: sqrt(Gh^2 + Gv^2)
    magnitude = np.sqrt(gh**2 + gv**2)

    # Normalização para 0-255
    if magnitude.max() > 0:
        magnitude = (magnitude / magnitude.max() * 255).astype(np.uint8)

    resultado[1:-1, 1:-1] = magnitude

    fim = time.time()
    return resultado, fim - inicio

if __name__ == "__main__":
    print("-" * 50)
    print("COMPARATIVO: MÁSCARA BOOLEANA vs TRATAMENTO MATRICIAL")
    print("-" * 50)

    img = criar_imagem_teste()
    Image.fromarray(img).save("original.png")
    print(f"[OK] Imagem original gerada (500x500).")

    # Execução Método 1
    res_mask, t_mask = detect_bordas_mascara_booleana(img)
    Image.fromarray(res_mask).save("bordas_mask.png")
    print(f"Método 1 (Máscara Booleana):    {t_mask:.6f}s")

    # Execução Método 2
    res_matriz, t_matriz = detect_bordas_tratamento_matricial(img)
    Image.fromarray(res_matriz).save("bordas_matriz.png")
    print(f"Método 2 (Tratamento Matricial): {t_matriz:.6f}s")

    print("-" * 50)
    print("Arquivos salvos: original.png, bordas_mask.png, bordas_matriz.png")
    print("Observe como o tratamento matricial (Sobel) é mais robusto ao ruído.")
