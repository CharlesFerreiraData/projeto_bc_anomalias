from src.utils import setup_environment, log_step
from src.ingestion import load_data
from src.processing import clean_to_silver, prepare_to_gold
from src.model import run_anomaly_detection
from src.evaluation import evaluate_model

def start_pipeline():
    # Prepara o ambiente
    setup_environment()
    
    log_step("Ingestão de Dados (Bronze)")
    # Substitua pelo caminho do seu dataset original
    load_data('data/raw_transactions.csv')
    
    log_step("Processamento e Limpeza (Silver)")
    clean_to_silver()
    
    log_step("Feature Engineering e Escalonamento (Gold)")
    prepare_to_gold()
    
    log_step("Treinamento do Isolation Forest e Detecção")
    df_results = run_anomaly_detection()
    
    # Exemplo de chamada de avaliação se você tiver as labels reais
    # evaluate_model(df_results['Class'], df_results['is_fraud'], df_results['anomaly_score'])
    
    print(f"\nPipeline finalizado com sucesso!")
    print(f"Transações suspeitas salvas na camada Gold.")

if __name__ == "__main__":
    start_pipeline()