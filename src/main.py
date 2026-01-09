import json 
from processors.markdown_gen import to_markdown
from processors.embedder import update_handbook
from agents.writer import generate_minuta
from dotenv import load_dotenv
load_dotenv()

def ingestao_inicial():
  with open('data/clientes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

  for cliente in data['clientes']:
        print(f"🔄 Processando Handbook: {cliente['nome']}...")
        md_text = to_markdown(cliente)
        update_handbook(cliente['id'], md_text)

if __name__ == "__main__":
    # 1. Popular o banco (Rodar sempre que o JSON atualizar)
    #ingestao_inicial()
    
    # 2. Simular o CTV pedindo a minuta do Eliel
    print("\n--- GERANDO MINUTA DE OURO ---")
    id_alvo = "cli-001" 
    minuta = generate_minuta(id_alvo)
    print(minuta)