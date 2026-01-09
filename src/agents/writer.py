from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from agents.prompts import SYSTEM_TEMPLATE
load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-small')

def generate_minuta(client_id):
  vectorstore = Chroma(
    collection_name="handbook_minuta_ouro",
    embedding_function=embedding,
    chroma_cloud_api_key="ck-DWLznDrDaomsTgzNru2DeyG6yrkiyKk1ZaBXYZ4efD9s",
    tenant="2e1877ad-987a-4121-a2cf-8e7d81665cdb",
    database="minuta_ouro",
  )

  data = vectorstore.get(where={"client_id": client_id})

  docs = data.get("documents", []) 

  if not docs:
    print(f"⚠️ Alerta: Nenhum documento encontrado para o cliente {client_id}")
    return "NENHUM DADO ENCONTRADO NO HANDBOOK PARA ESTE CLIENTE."
  
  contexto_completo = "\n\n---\n\n".join(docs)
  print(f"DEBUG - Contexto enviado: {contexto_completo}")

  prompt = ChatPromptTemplate.from_template(SYSTEM_TEMPLATE)
  model = ChatOpenAI(model='gpt-5-nano')

  rag_chain = ( 
    prompt 
    | model
    | StrOutputParser()
  )

  return rag_chain.invoke({
    "context": contexto_completo,
    "question": f"Gere a minuta para o cliente {client_id}"
  })