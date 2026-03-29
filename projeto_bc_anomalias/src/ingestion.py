import pandas as pd

def load_data(path_to_csv):
    # Simulando carga de dados de transações
    df = pd.read_csv(path_to_csv)
    df.to_parquet('data/bronze/transactions_raw.parquet')
    return df