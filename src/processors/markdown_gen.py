def to_markdown(data):
    """
    Transforma o JSON completo do cliente em um Handbook Markdown estruturado.
    """
    cliente_info = data['dadosCliente']
    cliente_nome = cliente_info['nome']
    
    md = f"# Handbook do Cliente: {cliente_nome}\n\n"

    # --- CAPÍTULO 1: PERFIL E GRUPO ---
    md += "## Perfil e Estrutura do Grupo\n"
    ge = cliente_info.get('grupoEconomico', {})
    md += f"- **Grupo Econômico:** {ge.get('nome', 'N/A')}\n"
    md += f"- **Potencial de Plantio:** {ge.get('areaTotalPlantioHa', 0)} hectares.\n"
    
    integrantes = [c['nome'] for c in ge.get('clientesDoGrupo', [])]
    md += f"- **Integrantes do Grupo:** {', '.join(integrantes)}.\n"
    
    gc = cliente_info.get('grupoCompra', {})
    if gc.get('possuiGrupoCompra'):
        md += f"- **Logística de Compra:** Vinculado à {gc.get('nomeGrupoCompra')}.\n\n"

    # --- CAPÍTULO 2: SITUAÇÃO COMERCIAL E ÚLTIMA COMPRA ---
    md += "## Situação Comercial e Comportamento de Compra\n"
    md += "### Funil por Produto:\n"
    for item in cliente_info.get('situacaoPorProduto', []):
        md += f"- {item['produto']}: {item['situacao'].replace('_', ' ').capitalize()}\n"
    
    last_buy = data.get('dadosUltimaCompra', {})
    md += f"\n### Detalhes da Última Compra ({last_buy.get('dataCompra')}):\n"
    md += f"- **Safra:** {last_buy.get('anoSafraComercial')}\n"
    md += f"- **Área Coberta:** {last_buy.get('areaTotalCompraHa')} Ha\n"
    for item in last_buy.get('itensComprados', []):
        md += f"- Item: {item['produto']} | Custo/Ha: R$ {item['custoPorHa']} | Tratamento: {item['tratamento']}\n"

    # --- CAPÍTULO 3: SAÚDE FINANCEIRA ---
    md += "\n## Saúde Financeira e Crédito\n"
    financeiro = data.get('financeiro', {})
    if financeiro.get('ultimaParcelaVencidaNaoPaga'):
        md += f"- ⚠️ **ALERTA FINANCEIRO:** Parcela vencida em {financeiro['ultimaParcelaVencidaNaoPaga']}.\n"
    
    proximaParcela = financeiro.get('proximoParcela', {})
    md += f"- **Próximo Vencimento:** {proximaParcela.get('dataVencimento')} no valor de R$ {proximaParcela.get('valor')}.\n\n"

    # --- CAPÍTULO 4: PROTEGE E PERFORMANCE TÉCNICA ---
    md += "## Histórico de Proteção e Performance\n"
    protege = data.get('protegeSoja', {})
    if protege.get('cadastrouUltimos5anos'):
        resumoAnual = protege.get('resumoAnual')
        
        for resumo in resumoAnual:
            md += f"- **Ano {resumo['ano']}:** Área Total {resumo['areaTotalHa']} Ha com confirmação de risco em {resumo['areaHaConfirmadaAno']} Ha.\n"
    
    dm = data.get('trabalhosDMSoja', {})
    if dm.get('possuiTrabalhoDM'):
        md += "### Resultados de Trabalhos DM:\n"
        for hist in dm.get('historico', []):
            md += f"- {hist['anoComercial']} ({hist['tipoLL']}): {hist['confronto']} -> {hist['resultado']}\n"

    # --- CAPÍTULO 5: SATISFAÇÃO E RECLAMAÇÕES ---
    md += "\n## Histórico de Satisfação (SAC/Reclamações)\n"
    reclamacoes = data.get('dadosReclamacoes', {}).get('ultConfirmadas', [])
    if not reclamacoes:
        md += "- Sem reclamações registradas.\n"
    else:
        for rec in reclamacoes:
            md += f"- **{rec['dataReclamacao']}**: {rec['tipoMotivo']} ({rec['cultivarReclamada']}). Nota Cliente: {rec['notaAvaliador']}. Obs: {rec['notaClienteObs']}\n"

    # --- CAPÍTULO 6: RELACIONAMENTO E EVENTOS ---
    md += "\n## Relacionamento e Engajamento\n"
    eventos = data.get('eventosAtto', {})

    attoTour = eventos.get('attoTour', {})
    eventoAlpha = eventos.get('eventoAlpha', {})

    if attoTour.get('participou'):
        md += f"- Participou do ATTO Tour em {eventos['attoTour']['data']}.\n"
    if eventoAlpha.get('participou'):
        md += f"- Confirmou presença no ATTO Alpha 2024 (Data: {eventos['eventoAlpha']['data']}).\n"

    if not attoTour.get('participou') and not eventoAlpha.get('participou'):
        md += f"- O Cliente não participou de nenhum evento ATTO"

    return md