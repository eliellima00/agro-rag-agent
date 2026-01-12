# Checklist de Avaliação do Minuto de Ouro

Esta checklist tem como objetivo padronizar a avaliação da qualidade do "Minuto de Ouro" gerado pelo sistema, comparando-o com um "Minuto de Ouro" de referência (gabarito).

## Informações do Teste

*   **ID do Cliente:** [Preencher com o ID do cliente]
*   **Nome do Arquivo JSON Original:** [Preencher com o nome do arquivo .json de entrada]
*   **Data da Avaliação:** [Preencher com a data]
*   **Avaliador:** [Preencher com o nome do avaliador]

---

## Critérios de Avaliação

Para cada item abaixo, marque "Conforme" se a saída da IA atende ao critério, "Não Conforme" se não atende, e "N/A" se não aplicável ao cenário.

### 1. Fidelidade Factual (Dados Diretos)

*   [ ] **CNPJ Correto:** O CNPJ no resumo corresponde ao do JSON original?
    *   **Observações:**
*   [ ] **Valores Financeiros:** Valores (dívidas, capital social, etc.) estão corretos e consistentes com o JSON?
    *   **Observações:**
*   [ ] **Datas:** Todas as datas (abertura, certidões, etc.) estão corretas?
    *   **Observações:**
*   [ ] **Nomes de Sócios/Pessoas:** Nomes de indivíduos e entidades estão reproduzidos corretamente?
    *   **Observações:**
*   [ ] **Outras Informações Chave:** Outros dados específicos do JSON foram transcritos sem erros?
    *   **Observações:**

### 2. Completude da Informação

*   [ ] **Informações Críticas Presentes:** Nenhuma informação essencial para a análise pré-venda foi omitida (ex: certidões negativas importantes, pendências fiscais, participações em outras empresas)?
    *   **Observações:**
*   [ ] **Contexto Adequado:** O resumo fornece contexto suficiente para entender as informações apresentadas?
    *   **Observações:**

### 3. Ausência de Alucinação

*   [ ] **Conteúdo Falso:** A IA não gerou informações que não estavam presentes no JSON original?
    *   **Observações:**

### 4. Qualidade da Síntese e Insights

*   [ ] **Clareza e Coerência:** O texto é claro, coeso e fácil de entender?
    *   **Observações:**
*   [ ] **Relevância dos Insights:** Os pontos principais e "insights" gerados são relevantes para a análise pré-venda?
    *   **Observações:**
*   [ ] **Tom e Estilo:** O tom e o estilo da linguagem estão adequados para um documento de briefing de vendas?
    *   **Observações:**

### 5. Formato e Estrutura

*   [ ] **Formato Markdown:** A saída está formatada corretamente em Markdown (cabeçalhos, listas, negritos, etc.)?
    *   **Observações:**
*   [ ] **Estrutura Padrão:** O resumo segue a estrutura esperada (seções específicas, ordem dos tópicos)? (Confirmar olhando `src/agents/prompts.py` e/ou exemplo de "Minuto de Ouro" ideal)
    *   **Observações:**

---

## Avaliação Geral

*   **Pontuação Total (Ex: de 0 a 100):** [Preencher]
*   **Comentários Adicionais:** [Qualquer observação geral sobre a qualidade do Minuto de Ouro]

---

## Próximos Passos (Ajustes Sugeridos)

*   [ ] Refinar o prompt para [especificar área]
*   [ ] Ajustar o pré-processamento/chunking dos dados para [especificar área]
*   [ ] Melhorar o pós-processamento da saída da IA
*   [ ] Outros: