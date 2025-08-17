<h1 align="center">📉 Telecom X – Parte 2: Prevendo Churn</h1>
<p align="center">
Este projeto foi desenvolvido durante meus estudos no <strong>Programa ONE - Oracle Next Education</strong>.
</p>

<h2>💡 Objetivo</h2> 
<p>
Este relatório analisa os fatores que influenciam a evasão (churn) e avalia o desempenho de modelos de classificação para prever quais clientes têm maior chance de cancelar seus serviços. O projeto é a continuação do Telecom X Challenge Parte 1, no qual os dados foram tratados e analisados. </p>
<h2>🛠️ Metodologia: </h2>
<ul>
  <li>Pré-processamento: seleção de variáveis, codificação e balanceamento.</li>
  <li>Modelos testados: Dummy, Decision Tree, Random Forest, KNN e Regressão Logística.</li>
  <li>Métricas: Acurácia, Precisão, Recall e F1-score, com foco no F1-score, devido ao desbalanceamento da base.</li>
</ul>

<h2>📈 Resultados: </h2>
<ul>
  <li>Logistic Regression (sem bal.): Recall alto (0.97), mas baixa precisão e F1-score.</li>
  <li>Com oversampling: Acurácia ~75%, Recall 0.80 e F1-score 0.63 → melhor equilíbrio.</li>
  <li>Com undersampling: Resultados próximos, mas recall inferior.</li>
</ul>
<h3>Conclusão: Oversampling foi a estratégia mais eficaz para equilibrar as métricas. </h3>

<h2> Principais Fatores que Influenciam a Evasão </h2>
<p>Aumentam churn:</p>
<ul> 
  <li>Gasto total elevado;</li>
  <li>Internet Fibra Óptica;</li>
  <li>Contratos mensais;</li>
  <li>Uso de Streaming;</li>
  <li>Pagamento via cheque eletrônico.</li>
</ul>

<p>Reduzem churn:</p>
<ul>
  <li>Tempo de contrato maior (tenure);</li>
  <li>Contrato de dois anos;</li>
  <li>Serviços adicionais (TechSupport, OnlineSecurity);</li>
  <li>Pagamentos automáticos.</li>
</ul>

<h2>👥 Estratégias de Retenção: </h2>
<ul>
  <li>Contratos mensais: migrar para planos mais longos com benefícios.</li>
  <li>Clientes de alto gasto: programas VIP e revisão de planos.</li>
  <li>Fibra óptica e streaming: foco em qualidade e pacotes integrados.</li>
  <li>Pagamentos automáticos: incentivos para adoção.</li>
  <li>Fidelidade: recompensas progressivas conforme o tempo de contrato.</li>
  <li>Suporte e segurança: reforçar comunicação e qualidade desses serviços.</li>
</ul>

<h2>🏁 Conclusão</h2>
<p>
  A regressão logística com oversampling apresentou melhor desempenho, identificando fatores críticos de evasão e proteção. O estudo reforça a importância de:
</p>
<ul>
  <li>Investir em contratos de longo prazo;</li>
  <li>Valorizar clientes de maior tempo;</li>
  <li>Melhorar suporte e serviços digitais;</li>
  <li>Monitorar continuamente os modelos preditivos para ajustar estratégias.</li>
</ul>
