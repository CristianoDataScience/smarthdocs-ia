import app.config
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.rag import get_qa_chain

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

qa_chain = get_qa_chain()

@app.get("/ask")
def ask(q: str):
    response = qa_chain.run(q)
    return {"response": response}