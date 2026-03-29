# Detecção de Anomalias em Transações Financeiras - Projeto BC

Este projeto implementa uma solução de ponta a ponta para a identificação de comportamentos atípicos e possíveis fraudes em transações financeiras.
Utilizando técnicas avançadas de aprendizado não supervisionado, o sistema é capaz de isolar registros que divergem significativamente do padrão
operacional padrão, garantindo maior segurança e integridade aos dados processados.

### Arquitetura de Dados

A solução foi estruturada seguindo os princípios da Medallion Architecture, garantindo a rastreabilidade e a qualidade dos dados em cada etapa do processo:

As camadas são organizadas da seguinte forma:
* **Bronze:** Armazena os dados em seu estado bruto (raw), preservando a fidelidade da fonte original para auditoria e reprocessamento.
* **Silver:** Contém os dados após processos de limpeza, remoção de duplicatas e tratamento de valores nulos, representando a "fonte da verdade" curada.
* **Gold:** Camada de consumo onde os dados são enriquecidos com Feature Engineering e escalonamento (RobustScaler), prontos para a ingestão pelo modelo
de Machine Learning.

### Metodologia e Modelo

O núcleo analítico utiliza o algoritmo Isolation Forest. Diferente de abordagens tradicionais que tentam modelar pontos normais, o Isolation Forest
isola anomalias explicitamente através de árvores de decisão aleatórias. Como anomalias são raras e possuem valores de atributos distintos, elas são
isoladas em caminhos mais curtos na estrutura da árvore, o que torna o modelo extremamente eficiente para detecção de fraudes em datasets desbalanceados.

Além do modelo, o pipeline inclui uma etapa de avaliação rigorosa focada em AUPRC (Area Under the Precision-Recall Curve), métrica superior à acurácia
para contextos onde a classe de interesse é minoritária.

### Estrutura do Repositório

O projeto está organizado para promover a modularização e o reaproveitamento de código:
* **data/**: Subdividido em bronze, silver e gold para persistência dos estados dos dados.
* **src/**: Contém os módulos de ingestão, processamento, modelagem e utilitários.
* **main.py**: Script orquestrador que executa o pipeline completo, desde a leitura do dado bruto até a geração dos alertas de anomalia.
* **requirements.txt**: Lista de dependências necessárias para a reprodução do ambiente.

### Como Executar

Para configurar o ambiente e executar o pipeline de detecção, utilize os comandos abaixo no terminal:

1. Instalação das dependências:
   `pip install -r requirements.txt`

2. Execução do pipeline:
   `python main.py`

Os resultados, incluindo as transações marcadas como suspeitas e os scores de anomalia, serão persistidos na camada Gold para análise posterior ou integração
com dashboards de monitoramento.

