# =========================
# README.md
# =========================
# SmartDocs AI 🚀

Plataforma de perguntas e respostas baseada em LLM + RAG.

## 🔥 Funcionalidades
- Perguntas inteligentes com base em documentos
- Pipeline de embeddings
- API REST com FastAPI
- Deploy com Docker e Kubernetes

## 🧠 Arquitetura
- Ingestão de dados
- Geração de embeddings
- Armazenamento em FAISS
- API de inferência com LLM

## ⚙️ Tecnologias
- Python
- FastAPI
- LangChain
- FAISS
- Docker
- Kubernetes

## ▶️ Como rodar localmente
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 🐳 Docker
```bash
docker build -t smartdocs-ai .
docker run -p 8000:8000 smartdocs-ai
```

## ☸️ Kubernetes
```bash
kubectl apply -f k8s-deployment.yaml
```

## 📌 Endpoint
GET /ask?q=SuaPergunta

## 💡 Exemplo
```bash
curl "http://localhost:8000/ask?q=O que é IA?"
```

## 🎯 Objetivo
Demonstrar pipeline completo de Machine Learning com LLM em produção.

---

## 🧠 Autor
Projeto desenvolvido para demonstração de habilidades em ML Engineering, RAG e MLOps.
