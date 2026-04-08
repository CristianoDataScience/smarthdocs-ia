# 🏥 SmartDocs IA - Saúde SP

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React" />
  <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI" />
  <img src="https://img.shields.io/badge/FAISS-VectorStore-blue?style=for-the-badge" alt="FAISS" />
</p>

O **SmartDocs IA** é uma plataforma baseada em Inteligência Artificial para leitura, processamento e atendimento de dúvidas sobre a rede governamental de saúde de São Paulo. Utilizando **Retrieval-Augmented Generation (RAG)** em bancos de dados vetoriais locais (FAISS), a ferramenta varre os relatórios em PDF com as listas oficiais de Unidades Básicas de Saúde (UBS) e extrai contextualmente os contatos, endereços e horários para o usuário final.

## ✨ Recursos Funcionais

- **Motor Vetorial Otimizado:** Download automático e fragmentação de extensa documentação (`PyPDFLoader`). Conversão via OpenAI Embeddings.
- **RAG Avançado:** Geração de respostas eficientes guiadas por Prompt Engineering com indução explícita de busca por telefones da prefeitura.
- **API Rápida (Microserviço):** Backend sólido e tipado com FastAPI (compatível com OpenAPI e retornos cross-origin).
- **Interface Premium em Chat:** PWA interativo rodando sobre React (Vite) aplicando requisições assíncronas com layout fluido e *Dark Glassmorphism*.

---

## 🛠 Tecnologias

**Back-End (Python)**
- `fastapi` e `uvicorn`
- `langchain`, `langchain-openai`, `langchain-community`
- `faiss-cpu` (Facebook AI Similarity Search)

**Front-End (ReactJS / Vite)**
- `React 18` + Vanilla UI Custom CSS Animations.

---

## 🚀 Como Executar Localmente

### 1. Requisitos Iniciais
- Python 3.10+
- Node.js & npm instalados

### 2. Configurações e Chaves Privadas
Crie um arquivo `.env` **na pasta raiz** do projeto. Ele já consta por padrão no nosso `.gitignore` e não deve ser comitado pra provedores Cloud Version Control como Github. Altere com sua API Key:

```env
OPENAI_API_KEY=sk-proj-SUA_CHAVE_PRIVADA_DA_OPENAI_AQUI
```

### 3. Rodando o Motor Backend (API e Vetorização)
Abra o seu terminal na raiz da pasta e execute as rotinas abaixo:

```bash
# 1. Instalar depedências gerais do backend
pip install -r data/requirements.txt

# 2. Re-gerar o FAISS VectorDB com os dados mais recentes do SUS/Prefeitura SP 
python setup_docs.py

# 3. Rodar o servidor da API (Estará online na porta 8000)
python -m uvicorn app.main:app
```

### 4. Subindo o Chatbot Visual (React Frontend)
Para integrar os dois lados e possuir uma interface amigável de usabilidade:

```bash
# 1. Vá para o subdiretório do aplicativo frontend
cd frontend

# 2. Instale as bibliotecas JavaScript e dependências react
npm install

# 3. Suba o servidor visual em modo dev
npm run dev
```

Acesse **`http://localhost:5173`** no seu navegador, faça uma pergunta sobre hospitais e teste todo o ecossistema integrado!

> **Nota de Segurança:** As suas informações privadas de tokens foram protegidas no arquivo `.env` local e configuradas via `.gitignore`. Nunca inclua dados da sua conta para uploads externos num ambiente de produção na nuvem sem o uso seguro de cofres de secrets.
