from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAI
from app.embeddings import get_embeddings


def load_vectorstore():
    embeddings = get_embeddings()
    return FAISS.load_local("vectorstore", embeddings, allow_dangerous_deserialization=True)


from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class QAChainWrapper:
    def __init__(self, chain):
        self.chain = chain
    def run(self, q: str):
        return self.chain.invoke(q)

def get_qa_chain():
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever()
    llm = OpenAI()

    template = """Use as peças de contexto a seguir para responder à pergunta no final.
Se o usuário pedir um número de telefone ou contato, você DEVE procurar e incluir o telefone da Unidade de forma explícita na resposta.
Se você não souber a resposta, apenas diga que não sabe, não tente inventar uma resposta. Sempre responda em português.
{context}
Question: {question}
Helpful Answer:"""
    prompt = PromptTemplate.from_template(template)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return QAChainWrapper(chain)