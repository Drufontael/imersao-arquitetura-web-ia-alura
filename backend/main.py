# Importa a classe FastAPI do módulo fastapi
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
import re

# Cria a instância da aplicação FastAPI
app = FastAPI()

# Adiciona o middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Caminho para a pasta de figurinhas (relativo ao diretório do main.py)
FIGURINHAS_DIR = os.path.join(os.path.dirname(__file__), "figurinhas-main")

app.mount("/imgs", StaticFiles(directory=FIGURINHAS_DIR), name="imgs")

# Define a rota para o endpoint GET "/"
@app.get("/")
def hello_world():
    # Retorna o dicionário que será convertido automaticamente para JSON
    return {"mensagem": "Olá, Tempest! 🌍"}

# Define a rota para o endpoint GET "/figurinhas"
@app.get("/figurinhas")
def listar_figurinhas():
    figurinhas = []

    for arquivo in sorted(os.listdir(FIGURINHAS_DIR)):
        # Espera arquivos no formato: 01-alan-turing.jpg
        match = re.match(r'^(\d+)-(.+)$', os.path.splitext(arquivo)[0])
        if not match:
            continue

        id_figurinha = int(match.group(1))
        # Converte "alan-turing" → "Alan Turing"
        nome = match.group(2).replace("-", " ").title()

        figurinhas.append({
            "id": id_figurinha,
            "nome": nome,
            "imagem_url": f"/imgs/{arquivo}"
        })

    return figurinhas
