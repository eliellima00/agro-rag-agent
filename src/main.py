import json 
from processors.markdown_gen import to_markdown
from processors.embedder import update_handbook
from processors.json_embedder import embed_json
from agents.writer import generate_minuto
from dotenv import load_dotenv
import os
load_dotenv()

def validate_envs():
    """Verifica se todas as variáveis necessárias estão presentes no .env"""
    required_env_vars = [
        "CHROMA_API_KEY",
        "CHROMA_TENANT",
        "CHROMA_DATABASE",
        "OPENAI_API_KEY",
    ]
    
    missing_vars = [var for var in required_env_vars if not os.getenv(var)]
    
    if missing_vars:
        raise EnvironmentError(
            f"❌ Erro: As seguintes variáveis de ambiente estão faltando no arquivo .env: {', '.join(missing_vars)}"
        )
    print("✅ Variáveis de ambiente validadas com sucesso.")

def ingestao_inicial_md():
  with open('data/cliente-1.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

    clienteId = data['id']
    nomeCliente = data['dadosCliente']['nome']
    
    print(f"🔄 Processando Handbook: {nomeCliente}...")

    md_text = to_markdown(data)

    update_handbook(clienteId, md_text)

def ingestao_inicial_json():
   with open('data/cliente-2.json', 'r', encoding='utf-8') as f:
    json_data = json.load(f)

    clienteId = json_data['id']
    nomeCliente = json_data['dadosCliente']['nome']
    
    print(f"🔄 Processando JSON: {nomeCliente}...")

    embed_json(clienteId, json_data)

if __name__ == "__main__":
    #ingestao_inicial()
    ingestao_inicial_json()
    #validate_envs()
    
    print("\n--- GERANDO minuto DE OURO ---")
    id_alvo = "cli-002" 
    minuto = generate_minuto(id_alvo)
    print(minuto)