import cv2
import urllib.request
import os
import shutil

# Caminho para o arquivo xml do haar cascade
cascade_path = os.path.join(cv2.data.haarcascades, 'haarcascade_frontalface_default.xml')
shutil.copy(cascade_path, 'demo_haar_cascade/haarcascade_frontalface_default.xml')

# URL de uma imagem de exemplo (Lena Söderberg é o padrão em visão computacional)
url = 'https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg'
image_path = 'demo_haar_cascade/lena.jpg'

try:
    urllib.request.urlretrieve(url, image_path)
    print(f"Imagem baixada com sucesso em {image_path}")
except Exception as e:
    print(f"Erro ao baixar imagem: {e}")
