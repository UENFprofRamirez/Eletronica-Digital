import cv2
import mahotas
import numpy as np
import matplotlib.pyplot as plt

def carregar_imagem(caminho):
    """
    Carrega uma imagem do disco e a converte para o espaço de cores RGB.
    """
    imagem = cv2.imread(caminho)
    if imagem is None:
        raise FileNotFoundError(f"Imagem não encontrada no caminho: {caminho}")
    return cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB)

def preprocessar_imagem(imagem):
    """
    Converte a imagem para tons de cinza e aplica um filtro de desfoque Gaussiano.
    """
    cinza = cv2.cvtColor(imagem, cv2.COLOR_RGB2GRAY)
    # Suavização para reduzir ruídos e detalhes internos das roupas
    suave = cv2.GaussianBlur(cinza, (7, 7), 0)
    return suave

def segmentar_imagem(img_suave):
    """
    Aplica Thresholding de Otsu, Canny e operações morfológicas para isolar as pessoas.
    """
    # 1. Thresholding de Otsu (Binarização)
    T = mahotas.thresholding.otsu(img_suave)
    binaria = (img_suave < T).astype(np.uint8) * 255

    # 2. Detector de Bordas Canny
    # Usamos para ajudar a destacar contornos e separar objetos
    bordas = cv2.Canny(img_suave, 50, 150)

    # 3. Integração do Canny: subtraímos as bordas da imagem binária
    # para ajudar na separação de pessoas encostadas.
    binaria_com_bordas = cv2.subtract(binaria, bordas)

    # 4. Operações morfológicas
    kernel = np.ones((3,3), np.uint8)

    # Fechamento para unir partes que a binarização separou (como partes da mesma pessoa)
    fechamento = cv2.morphologyEx(binaria_com_bordas, cv2.MORPH_CLOSE, kernel, iterations=1)

    # Erosão para tentar separar pessoas que estão muito próximas
    erosao = cv2.erode(fechamento, kernel, iterations=1)

    return erosao

def contar_objetos(img_binaria, area_minima=150):
    """
    Conta o número de objetos (pessoas) usando mahotas.label e filtra por área mínima.
    """
    # Rotulagem dos objetos
    rotulos, n_objetos = mahotas.label(img_binaria)

    # Filtragem por área para evitar contar ruídos como pessoas
    contagem_final = 0
    img_filtrada = np.zeros_like(img_binaria)

    for i in range(1, n_objetos + 1):
        area = np.sum(rotulos == i)
        if area > area_minima:
            contagem_final += 1
            img_filtrada[rotulos == i] = 255

    return contagem_final, img_filtrada

def exibir_resultados(original, processada, contagem):
    """
    Exibe os resultados e salva a imagem.
    """
    plt.figure(figsize=(15, 7))

    plt.subplot(1, 2, 1)
    plt.imshow(original)
    plt.title("Imagem Original")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(processada, cmap='gray')
    plt.title(f"Máscara de Segmentação Filtrada - Contagem: {contagem}")
    plt.axis("off")

    plt.tight_layout()
    plt.savefig("resultado_final.png")
    print(f"Número de pessoas detectadas: {contagem}")
    print("O resultado foi salvo em 'resultado_final.png'")
    plt.show() # Essencial para o Google Colab

def main():
    try:
        caminho = "pessoas1.jpeg"
        img = carregar_imagem(caminho)
        suave = preprocessar_imagem(img)
        binaria_bruta = segmentar_imagem(suave)

        # Agora pegamos tanto o número quanto a imagem filtrada para exibição
        num_pessoas, img_filtrada = contar_objetos(binaria_bruta)

        exibir_resultados(img, img_filtrada, num_pessoas)
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    main()
