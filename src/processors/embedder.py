# Gerência o ChromaDB (Add/Update/Delete)
from langchain_text_splitters import MarkdownHeaderTextSplitter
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

collection = chroma_client.get_or_create_collection(name="minuto_ouro")

def update_handbook(client_id, markdown_text):
  """
  Divide o markdown por headers e faz o upsert no ChromaDB.
  """

  headers_to_split_on = [("##", "Capitulo")]
  splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)

  chunks = splitter.split_text(markdown_text)

  # Remover os dados antigos
  collection.delete(where={"client_id": client_id})

  documents = []
  metadatas = []
  ids = []

  for i, chunk in enumerate(chunks):
    documents.append(chunk.page_content)

    metadatas.append({
      "client_id": client_id,
      "capitulo": chunk.metadata.get("Capitulo", "Geral")
    })

    ids.append(f"{client_id}_chunk_{i}")
  
  embeddings = embedding_model.embed_documents(documents)

  collection.add(
    embeddings=embeddings,
    documents=documents,
    metadatas=metadatas,
    ids=ids
  )

  return f"Sucesso: {len(documents)} capítulos indexados para o cliente {client_id}."

