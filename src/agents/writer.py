from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from agents.prompts import SYSTEM_TEMPLATE
import os
load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-small')

def generate_minuto(client_id):
  vectorstore = Chroma(
    collection_name="minuto_ouro_json", # minuto_ouro | minuto_ouro_json
    embedding_function=embedding,
    chroma_cloud_api_key=os.getenv("CHROMA_API_KEY"),
    tenant=os.getenv("CHROMA_TENANT"),
    database=os.getenv("CHROMA_DATABASE"),
  )

  data = vectorstore.get(where={"client_id": client_id})

  docs = data.get("documents", []) 

  if not docs:
    print(f"⚠️ Alerta: Nenhum documento encontrado para o cliente {client_id}")
    return "NENHUM DADO ENCONTRADO NO HANDBOOK PARA ESTE CLIENTE."
  
  contexto_completo = "\n\n---\n\n".join(docs)

  print(contexto_completo)

  prompt = ChatPromptTemplate.from_template(SYSTEM_TEMPLATE)
  model = ChatOpenAI(model='gpt-5-nano', streaming=True)

  rag_chain = ( 
    prompt 
    | model
    | StrOutputParser()
  )

  for chunk in rag_chain.stream({
    "context": contexto_completo,
  }):
    print(chunk, end="", flush=True)