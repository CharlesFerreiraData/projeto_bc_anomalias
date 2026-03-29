import pandas as pd
from sklearn.preprocessing import RobustScaler

def clean_to_silver():
    df = pd.read_parquet('data/bronze/transactions_raw.parquet')
    # Limpeza básica e remoção de duplicatas
    df_clean = df.drop_duplicates().dropna()
    df_clean.to_parquet('data/silver/transactions_clean.parquet')

def prepare_to_gold():
    df = pd.read_parquet('data/silver/transactions_clean.parquet')
    # Escalonamento para lidar com outliers (comum em detecção de anomalias)
    scaler = RobustScaler()
    df['Amount_Scaled'] = scaler.fit_transform(df[['Amount']])
    
    # Salvando os dados prontos para o modelo
    df.to_parquet('data/gold/transactions_final.parquet')