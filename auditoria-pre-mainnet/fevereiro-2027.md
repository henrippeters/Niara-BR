# Edição de 1º de fevereiro de 2027 e preparação regulatória de fevereiro

## Escopo e definição de entrega

No Brasil, inventariar todos os ramos do direito, mantendo o recorte federal para a edição de fevereiro. Estados e municípios permanecem no backlog territorial. Delimitar explicitamente série, autoridade e período histórico. No exterior, cobrir valores mobiliários e criptoativos; acrescentar requisitos conexos apenas quando condicionarem oferta, intermediação, negociação, custódia ou serviço cripto. [Matriz inicial por país e jurisdição](jurisdicoes.json).

A edição de 01/02 é um conjunto reproduzível de fontes e lacunas para revisão humana. Medir separadamente (1) cobertura de cada série; (2) suficiência da evidência para cada operação e território de lançamento; (3) estado de preparação do pedido. Um país com fontes cadastradas pode ainda não ter elementos suficientes para uma decisão sobre o lançamento.

## Caminho crítico

| Janela | Trabalho em paralelo | Evidência de saída |
|---|---|---|
| 03–10/12 | Produto documenta a entidade, usuários e emissores de cada país, ativo, fluxo de ordens e dinheiro, controle das chaves, delegação, liquidação, remuneração e fornecedores. Curadoria enumera fontes oficiais e séries por órgão. | Lista de mercados de lançamento validada pelo fundador; mapa por produto, entidade, atividade e território. |
| 11–23/12 | Manter coletas brasileiras. Separar atos gerais, versões históricas, anexos, jurisprudência e revisões OCR. Para cada jurisdição externa, começar pelo diário oficial, texto consolidado, regulador de valores mobiliários, regulador de cripto e cadastro de autorizados. | Denominadores e contagens por série; matriz de sobreposição para tokens que podem ser instrumentos financeiros. Prioridade aos destinos comerciais confirmados e, provisoriamente, Argentina, México e Colômbia na América Latina. |
| 24/12–10/01 | Preservar versões, classificar mudanças e resolver primeiro diferenças capazes de alterar uma conclusão de produto. Vincular documentos comuns uma vez por hash e criar referências nos temas pertinentes. | Pelo menos uma consulta histórica reproduzível por fluxo relevante; lista nominal de normas, artigos e territórios pendentes. |
| 11–24/01 | Confrontar os cenários com o produto em demonstração, inclusive restrições e fluxos de exceção. Levantar formulários e instruções oficiais para os mercados candidatos. | Dossiês preliminares por operação. Fatos faltantes, divergências e temas de assessoria local identificados. |
| 25–31/01 | Conferir integridade, URLs, versões e vínculos alteradores. Separar omissões críticas das lacunas históricas de menor impacto. | Manifesto de commits e hashes, data de corte, testes de reprodução e bloqueadores para cada operação. |
| 01/02 | Fixar a edição candidata. Continuar ingestão numa linha de atualização posterior. | Entrega formal à equipe jurídica da edição, dos dossiês e da fila de decisões. |
| 01–07/02 | Jurídico valida os fatos, enquadramento e autoridade competente. | Classificação por mercado: exige pedido, exige esclarecimento, hipótese de dispensa a fundamentar, atividade vedada ou fatos insuficientes. |
| 08–14/02 | Preparar consulta prévia ou pedido quando cabível. | Checklist do procedimento oficial vigente, documentos societários, governança, controles, responsáveis e evidência de implementação. |
| 15–21/02 | Ajustar produto, termos, evidências técnicas e minutas. | Matriz exigência → controle → teste → responsável; pendências de terceiros e traduções identificadas. |
| 22/02–01/03 | Revisar alterações posteriores ao corte, testar operações afetadas e deliberar por mercado. | Parecer e decisão do responsável; eventual protocolo apenas com autorização expressa e dossier completo. Protocolo, autorização e data de lançamento são marcos distintos. |

## Organização para escala

- Usar um identificador estável para ato, versão, idioma e dispositivo. Guardar original uma única vez; referenciar por hash nas coleções temáticas e persistir fonte, datas e relações.
- Para cada repositório novo: confirmar titular e descrição, identificar a jurisdição, registrar séries oficiais e responsáveis, conferir primeiro lote com hash e demonstrar uma execução diária pelo relógio antes de marcar manutenção.
- Painel por série: tamanho do inventário oficial, novos documentos íntegros líquidos por dia, divergências materiais, OCR pendente, impedimentos de acesso, revisões humanas e última execução agendada bem-sucedida. Medir sete dias corridos antes de projetar a conclusão.
- Priorizar referências afetadas por alteração, atos com eficácia futura e regras que mudem obrigações de uma atividade. Conservar os objetos antigos e submeter divergências materiais a revisão. Contar documentos duplicados entre áreas apenas uma vez.
- Fila de auditoria por mercado: P0 quando o tema pode impedir a atividade; P1 quando exige adaptar produto, documentos ou controles; P2 para ampliação histórica e assuntos sem impacto demonstrado no lançamento. A equipe jurídica valida a prioridade.
- Distinguir UE e Estados-Membros. No Canadá, identificar a autoridade provincial ou territorial aplicável. Na China, separar China continental de Hong Kong e Macau quando houver vínculo. A identificação de restrições ou de ausência de via autorizativa é um resultado possível da pesquisa.

## Onde acompanhar

[Conferência de horários efetivos](saude-operacional.json) · [Fila de revisão da CVM](https://github.com/henrippeters/CVM-BR/tree/main/auditoria/fila-revisao) · [BC](https://github.com/henrippeters/BC-BR/blob/main/auditoria/resultado.json) · [Receita](https://github.com/henrippeters/RFB/blob/main/cobertura.json) · [Coleção da UE](https://github.com/henrippeters/MiCA-ESMA-EU) · [Modelo de dossiê](modelo-dossie.json)
