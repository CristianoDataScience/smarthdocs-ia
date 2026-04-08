import os
import ssl
import urllib.request

ssl._create_default_https_context = ssl._create_unverified_context
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

PDF_URL = "https://drive.prefeitura.sp.gov.br/cidade/secretarias/upload/2024_05_08_Relacao_da_UBS_da_Cidade_de_Sao_Paulo.pdf"
PDF_FILENAME = "2024_05_08_Relacao_da_UBS_da_Cidade_de_Sao_Paulo.pdf"

def download_pdf():
    print(f"Downloading PDF from {PDF_URL}...")
    try:
        req = urllib.request.Request(PDF_URL, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response, open(PDF_FILENAME, 'wb') as out_file:
            out_file.write(response.read())
        print("PDF downloaded successfully!")
    except Exception as e:
        print(f"Failed to download PDF: {e}")
        exit(1)

def ingest_data():
    if not os.path.exists(PDF_FILENAME):
        download_pdf()
        
    print("Loading PDF...")
    loader = PyPDFLoader(PDF_FILENAME)
    pages = loader.load_and_split()
    
    print("Splitting text...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = text_splitter.split_documents(pages)
    
    print("Generating embeddings and creating FAISS index...")
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    
    print("Saving FAISS index locally...")
    vectorstore.save_local("vectorstore")
    print("Indexação concluída com sucesso!")

if __name__ == "__main__":
    if os.path.exists("sus_ubs_locations.pdf"):
        print("Removing old PDF sus_ubs_locations.pdf...")
        try:
            os.remove("sus_ubs_locations.pdf")
        except:
            pass
    ingest_data()
