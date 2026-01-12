# Gerência o ChromaDB (Add/Update/Delete)
from langchain_text_splitters import RecursiveJsonSplitter
__import__('sys').modules['sqlite3'] = __import__('pysqlite3')
import chromadb
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
import os

chroma_client  = chromadb.CloudClient(
    api_key=os.getenv("CHROMA_API_KEY"),
    tenant=os.getenv("CHROMA_TENANT"),
    database=os.getenv("CHROMA_DATABASE"),
)

embedding_model = OpenAIEmbeddings(model='text-embedding-3-small')

collection = chroma_client.get_or_create_collection(name="minuto_ouro_json")

def embed_json(client_id, json_data):
  """
  Divide o markdown por headers e faz o upsert no ChromaDB.
  """

  splitter = RecursiveJsonSplitter(max_chunk_size=300)

  docs = splitter.create_documents(texts=[json_data])

  documents = []
  metadatas = []
  ids = []

  for i, chunk in enumerate(docs):
    documents.append(chunk.page_content)

    metadatas.append({
      "client_id": client_id,
    })

    ids.append(f"{client_id}_chunk_{i}")
  
  embeddings = embedding_model.embed_documents(documents)

  collection.add(
    embeddings=embeddings,
    documents=documents,
    metadatas=metadatas,
    ids=ids
  )

  return f"Sucesso: {len(documents)} json indexados para o cliente {client_id}."

