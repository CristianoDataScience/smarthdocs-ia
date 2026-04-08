from langchain_openai import OpenAIEmbeddings
# or from langchain.embeddings.openai import OpenAIEmbeddings

def get_embeddings():
    return OpenAIEmbeddings()
