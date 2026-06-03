# detector-de-objetos
# Scanner com YOLO 🚀

Este repositório contém um protótipo funcional e leve de uma aplicação web para detecção de objetos em tempo real utilizando **Streamlit** e **YOLOv8 (Ultralytics)**. O projeto foi estruturado em um arquivo único em Python, otimizado para deploy imediato em plataformas de nuvem como o **Render**.

---

## 📋 Funcionalidades

* **Interface Web Fluida:** Desenvolvida inteiramente em Streamlit com layout centralizado e responsivo.
* **Captura Nativa de Câmera:** Utiliza o componente de câmera do Streamlit para capturar imagens diretamente do dispositivo do usuário.
* **Detecção Avançada de Objetos:** Integração com o modelo `yolov8n` (versão nano), garantindo inferências rápidas mesmo em ambientes sem GPU dedicada.
* **Cache Inteligente:** Carregamento otimizado do modelo YOLO em memória para evitar gargalos durante o uso.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.9+**
* **Streamlit** (Interface do usuário)
* **Ultralytics YOLOv8** (Inteligência artificial e visão computacional)
* **OpenCV / NumPy** (Manipulação e processamento de imagens)

---

## 📦 Estrutura de Arquivos

Como o objetivo é a prototipagem rápida e simplicidade no deploy, o projeto necessita de apenas dois arquivos principais:

```bash
.
├── app.py              # Código-fonte principal da aplicação
└── requirements.txt    # Dependências do projeto para o deploy

```

---

## 🚀 Como Executar Localmente

### 1. Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

```

### 2. Configurar o Ambiente Virtual (Recomendado)

```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate

```

### 3. Instalar as Dependências

Crie um arquivo `requirements.txt` com o seguinte conteúdo:

```text
streamlit
ultralytics
opencv-python-headless
numpy

```

E instale-os rodando:

```bash
pip install -r requirements.txt

```

### 4. Executar a Aplicação

```bash
streamlit run app.py

```

---

## ☁️ Deploy no Render

Para hospedar este projeto gratuitamente no **Render**, siga os passos abaixo:

1. Conecte sua conta do GitHub ao [Render](https://render.com/).
2. Crie um novo **Web Service**.
3. Selecione o repositório deste projeto.
4. Configure os campos de build da seguinte forma:
* **Runtime:** `Python`
* **Build Command:** `pip install -r requirements.txt`
* **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`


5. Clique em **Deploy Web Service**.

> **Nota:** Por ser uma aplicação de visão computacional executada no Render (plano gratuito), a versão nano do YOLO (`yolov8n.pt`) foi escolhida estrategicamente para se adequar aos limites de memória RAM da plataforma.


#AUTORES
Maria Eduarda dos Santos Vicente
