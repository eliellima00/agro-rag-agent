def to_markdown(cliente):
    """
    Converte o JSON do cliente para um Handbook Markdown focado em insights para o CTV.
    """
    grupoEconomico = cliente.get('grupoEconomico', {})
    grupoCompra = cliente.get('grupoCompra', {})
    
    md = f"# Handbook do Cliente: {cliente['nome']}\n\n"
    
    # --- CAPÍTULO: PERFIL E ESTRUTURA ---
    md += "## Perfil e Grupo Econômico\n"
    md += f"- **Grupo Econômico:** {grupoEconomico.get('nome', 'Independente')}\n"
    md += f"- **Área Total de Plantio:** {grupoEconomico.get('areaTotalPlantioHa', 0)} hectares.\n"
    
    integrantes = [c['nome'] for c in grupoEconomico.get('clientesDoGrupo', [])]
    md += f"- **Composição do Grupo:** {', '.join(integrantes)}.\n"
    
    if grupoCompra.get('possuiGrupoCompra'):
        md += f"- **Grupo de Compra:** Vinculado à {grupoCompra.get('nomeGrupoCompra')}.\n"
    else:
        md += "- **Grupo de Compra:** Não pertence à um grupo de compras.\n"
    
    # --- CAPÍTULO: FUNIL DE VENDAS POR PRODUTO ---
    md += "\n## Situação Atual por Produto\n"
    for item in cliente.get('situacaoPorProduto', []):
        status = item['situacao'].replace('_', ' ').capitalize()
        md += f"- **{item['produto']}:** Status de {status}.\n"
    
    # --- CAPÍTULO: HISTÓRICO DE INTERAÇÕES ---
    md += "\n## Histórico Recente e Notas de Campo\n"
    interacoes = cliente.get('ultimasInteracoesGrupoEconomico', [])
    if not interacoes:
        md += "Não há interações registradas recentemente.\n"
    else:
        for inter in interacoes:
            md += f"### {inter['data']} - {inter['categoria']}\n"
            md += f"- **Produto:** {inter['produto']}\n"
            md += f"- **Responsável:** {inter['responsavel']}\n"
            md += f"- **Conclusão:** {inter['descricaoConclusao']}\n\n"
            
    return md