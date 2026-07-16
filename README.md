# 🏆 Tempest Album - Tensei Shitara Slime Datta Ken

Este é um projeto interativo de um **Álbum de Figurinhas**, desenvolvido e customizado a partir da **Imersão Alura**. O projeto simula a experiência de colecionar figurinhas digitais dos personagens mais emblemáticos do anime **"That Time I Got Reincarnated as a Slime"** (incluindo líderes da Federação Jura Tempest, os Reis Demônios do Octagram, aliados de nações vizinhas, Dragões Verdadeiros e subordinados especiais).

O grande diferencial deste projeto é a imersão e a experiência do usuário: o usuário pode folhear as páginas do álbum com animações físicas realistas (virada de página), interagir com efeitos sonoros de papel gerados dinamicamente e visualizar as figurinhas colecionáveis carregadas de uma API backend.

---

## 📁 Estrutura do Projeto

```
imersao-arquitetura-web-ia-alura/
├── backend/
│   ├── figurinhas-main/   # Imagens das figurinhas (.jpg)
│   ├── venv/              # Ambiente virtual Python
│   └── main.py            # API FastAPI
├── frontend/
│   ├── index.html         # Estrutura do álbum
│   ├── style.css          # Estilização
│   └── app.js             # Lógica e integração com a API
└── README.md
```

---

## 🔧 Backend

O backend é uma API REST construída com **FastAPI** (Python) que serve as figurinhas para o frontend.

### 📄 main.py

* **Objetivo:** Expor endpoints HTTP para fornecer dados das figurinhas e servir as imagens estaticamente.
* **Funcionalidades:**
  * Configura o middleware **CORS** para permitir requisições do frontend local (portas 5500).
  * Monta o diretório `figurinhas-main/` como rota estática em `/imgs`, servindo as imagens diretamente.
  * **`GET /`** — Endpoint de health-check que retorna uma mensagem de boas-vindas.
  * **`GET /figurinhas`** — Lista todos os arquivos de imagem da pasta `figurinhas-main/`, extrai o ID e o nome de cada personagem a partir do nome do arquivo (ex: `01-rimuru-tempest.jpg` → id `1`, nome `"Rimuru Tempest"`) e retorna um JSON com `id`, `nome` e `imagem_url`.

### 🚀 Como executar o Backend

1. Acesse a pasta `backend` e ative o ambiente virtual:
   ```bash
   cd backend
   # Windows
   venv\Scripts\activate
   # Linux/macOS
   source venv/bin/activate
   ```
2. Instale as dependências (caso necessário):
   ```bash
   pip install fastapi uvicorn
   ```
3. Inicie o servidor:
   ```bash
   uvicorn main:app --reload
   ```
   A API ficará disponível em: **http://localhost:8000**

### 🛣️ Endpoints da API

| Método | Rota           | Descrição                                        |
|--------|----------------|--------------------------------------------------|
| GET    | `/`            | Health-check — retorna mensagem de boas-vindas   |
| GET    | `/figurinhas`  | Lista todas as figurinhas com id, nome e URL     |
| GET    | `/imgs/{nome}` | Serve a imagem estática da figurinha             |

---

## 🎨 Frontend

O frontend é uma SPA (Single Page Application) construída com HTML, CSS e JavaScript puros, sem frameworks adicionais.

### 1. 🌐 index.html

* **Objetivo:** Definir a estrutura semântica das páginas e os slots de cada personagem do anime.
* **Funcionalidades:**
  * Define as divisões físicas do álbum: Capa, Contracapa e as páginas temáticas divididas por categorias do anime (Líderes de Tempest, Defensores/Guerreiros, Reis Demônios/Octagram, Aliados, Dragões Verdadeiros e Subordinados).
  * Cria os compartimentos vazios (*slots*) onde as figurinhas dos personagens serão inseridas, contendo o número (#01 a #30), o nome do personagem e seu papel no universo da história.
  * Estrutura elementos de controle de som e os botões de navegação lateral (Página Anterior/Próxima).
  * Importa as dependências (Google Fonts, `style.css`, `app.js` e a biblioteca de folheamento `St.PageFlip` via CDN).

### 2. 🎨 style.css

* **Objetivo:** Estilizar o álbum com estética moderna e sombria baseada em tons de **bordô** (vinho/burgundy).
* **Funcionalidades:**
  * Define variáveis de CSS para a paleta de cores escuras e bordô neon que dão um tom místico e de fantasia ao álbum.
  * Adiciona efeitos de sombreado e transição que trazem profundidade física às dobras das páginas ao meio e nas laterais do livro.
  * Implementa a animação de *glitch* cibernético para o título principal do projeto na capa.
  * Aplica efeitos de flutuação dinâmica e efeitos 3D na esfera tecnológica central e nas mini-figurinhas colecionáveis da capa.
  * Configura o visual dos slots de figurinhas em estado "vazio" (bordas tracejadas) e "colado" (inserindo efeito de overlay escurecido sobre a foto com o nome da personalidade na base, além de uma animação de transição suave de colagem).

### 3. ⚡ app.js

* **Objetivo:** Controlar o comportamento interativo e a integração com o servidor.
* **Funcionalidades:**
  * **Conectividade com API:** Realiza requisições HTTP do tipo `GET` na rota `/figurinhas` da API do backend (`http://localhost:8000`), mapeia as imagens retornadas de acordo com o ID correspondente e renderiza dinamicamente as fotos nos respectivos slots.
  * **Interatividade de Dobra Física:** Inicializa e configura a biblioteca `St.PageFlip`, adaptando o arraste por mouse ou touch de forma que o livro responda com física de virada de página apenas sob movimentos intencionais.
  * **Efeitos Sonoros Analógicos:** Utiliza a tecnologia nativa **Web Audio API** do navegador para criar em tempo real e sintetizar o som de papel raspando/virando (utilizando ruído branco processado por filtros passa-banda e passa-baixa e curvas de volume controladas), eliminando a necessidade de carregar arquivos pesados de áudio externos.
  * **Navegação Multimodal:** Implementa escutas de eventos para navegação manual via botões da tela e setas direcionais do teclado.

### 🚀 Como executar o Frontend

* Abra o arquivo `frontend/index.html` em seu navegador de preferência, **ou**
* Utilize uma extensão de servidor local (como *Live Server* no VS Code) para evitar restrições de CORS.

> ⚠️ **Importante:** O backend deve estar em execução antes de abrir o frontend para que as figurinhas sejam carregadas corretamente.

---

## 🚀 Execução Completa do Projeto

1. **Inicie o backend:**
   ```bash
   cd backend
   venv\Scripts\activate   # Windows
   uvicorn main:app --reload
   ```
2. **Abra o frontend:**
   * Abra `frontend/index.html` com o *Live Server* do VS Code, ou diretamente no navegador.

---

## 🛠️ Tecnologias Utilizadas

### Backend
* **Python 3** (Linguagem principal)
* **FastAPI** (Framework web de alta performance)
* **Uvicorn** (Servidor ASGI)

### Frontend
* **HTML5** (Estruturação semântica)
* **CSS3** (Estilização avançada, CSS Variables, Keyframes)
* **JavaScript ES6** (Requisições assíncronas, manipulação de DOM)
* **Web Audio API** (Sintetização de efeitos sonoros em tempo real)
* **St.PageFlip** (Biblioteca JS para simulação física de folheamento)
