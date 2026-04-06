import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

def demo_haar_cascade():
    # 1. Carregar a imagem
    img_path = 'demo_haar_cascade/lena.jpg'
    img = cv2.imread(img_path)
    if img is None:
        print("Erro ao carregar a imagem.")
        return
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # 2. Converter para Tons de Cinza (Grayscale)
    # Haar Cascades operam em imagens de um único canal para simplificar cálculos.
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Simular Filtros de Haar (Haar-like features)
    # Haar-like features são basicamente filtros que calculam a diferença de somas de pixels em áreas adjacentes.

    # Filtro de Borda Horizontal (Edge feature)
    # Representa a diferença entre a metade superior e inferior de um retângulo.
    kernel_edge_h = np.array([[-1, -1, -1],
                              [ 1,  1,  1],
                              [ 0,  0,  0]])
    edge_h = cv2.filter2D(gray, -1, kernel_edge_h)

    # Filtro de Borda Vertical (Edge feature)
    kernel_edge_v = np.array([[-1,  1,  0],
                              [-1,  1,  0],
                              [-1,  1,  0]])
    edge_v = cv2.filter2D(gray, -1, kernel_edge_v)

    # Filtro de Linha (Line feature)
    # Diferença entre uma faixa central e as laterais (ex: detectar o nariz ou ponte dos olhos)
    kernel_line = np.array([[-1, 2, -1],
                            [-1, 2, -1],
                            [-1, 2, -1]])
    line_feat = cv2.filter2D(gray, -1, kernel_line)

    # 4. Detecção Real com Haar Cascade
    cascade_path = 'demo_haar_cascade/haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)

    # detectMultiScale aplica milhares desses filtros em diferentes escalas
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    img_detection = img_rgb.copy()
    for (x, y, w, h) in faces:
        cv2.rectangle(img_detection, (x, y), (x+w, y+h), (0, 255, 0), 3)

    # 5. Visualização Passo a Passo
    plt.figure(figsize=(15, 10))

    plt.subplot(2, 3, 1)
    plt.title("1. Imagem Original")
    plt.imshow(img_rgb)
    plt.axis('off')

    plt.subplot(2, 3, 2)
    plt.title("2. Tons de Cinza\n(Reduz complexidade)")
    plt.imshow(gray, cmap='gray')
    plt.axis('off')

    plt.subplot(2, 3, 3)
    plt.title("3. Filtro de Borda (Haar Edge)\n(Detecta contrastes)")
    plt.imshow(edge_h, cmap='gray')
    plt.axis('off')

    plt.subplot(2, 3, 4)
    plt.title("4. Filtro de Linha (Haar Line)\n(Útil para olhos/nariz)")
    plt.imshow(line_feat, cmap='gray')
    plt.axis('off')

    plt.subplot(2, 3, 5)
    plt.title("5. Detecção Final\n(Cascata de Classificadores)")
    plt.imshow(img_detection)
    plt.axis('off')

    plt.tight_layout()
    plt.savefig('demo_haar_cascade/resultado_passo_a_passo.png')
    print("Visualização salva em demo_haar_cascade/resultado_passo_a_passo.png")
    # plt.show() # Removido para execução em ambiente sem display

if __name__ == "__main__":
    demo_haar_cascade()
