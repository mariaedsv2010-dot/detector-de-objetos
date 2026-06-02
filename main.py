import streamlit as st
import cv2
from ultralytics import YOLO
import numpy as np

# 1. Configuração da página do Streamlit
st.set_page_config(
    page_title="Scanner com Yolo",
    layout="centered"
)

st.title("Scanner com YOLO")
st.write("Protótipo rápido para detecção de objetos em tempo real utilizando a câmera.")

# 2. Inicialização e cache do modelo YOLO para otimização de performance
@st.cache_resource
def load_yolo_model():
    # Carrega a versão nano do YOLOv8 (leve e ideal para deploy na nuvem como o Render)
    return YOLO("yolov8n.pt")

model = load_yolo_model()

# 4. Interface com botão para ativar o acesso à câmera
# O componente 'camera_input' do Streamlit abre a câmera nativa do dispositivo do usuário
img_file_buffer = st.camera_input("Clique no botão abaixo para tirar uma foto e escanear")

# 3. Processamento da imagem e detecção de objetos caso uma captura seja feita
if img_file_buffer is not None:
    # Converte o buffer da imagem capturada para um formato legível pelo OpenCV e NumPy
    bytes_data = img_file_buffer.getvalue()
    cv2_img = cv2.imdecode(np.frombuffer(bytes_data, np.uint8), cv2.IMREAD_COLOR)
    
    # Executa a inferência do YOLO no frame capturado
    results = model(cv2_img)
    
    # Renderiza os resultados (caixas delimitadoras e labels) diretamente na imagem original
    annotated_frame = results[0].plot()
    
    # Converte de BGR (OpenCV) para RGB (Streamlit) para exibição correta das cores
    annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
    
    # Exibe o resultado final processado na tela do Streamlit
    st.subheader("Resultado da Detecção")
    st.image(annotated_frame_rgb, channels="RGB", use_container_width=True)