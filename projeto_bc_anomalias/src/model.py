from sklearn.ensemble import IsolationForest
import pandas as pd

def run_anomaly_detection():
    df = pd.read_parquet('data/gold/transactions_final.parquet')
    
    # Selecionando colunas numéricas para o modelo
    X = df.drop(['Class', 'Time'], axis=1, errors='ignore')
    
    # Isolation Forest: foca em isolar observações raras
    model = IsolationForest(contamination=0.01, random_state=42)
    df['anomaly_score'] = model.fit_predict(X)
    
    # -1 é anomalia, 1 é normal. Vamos mapear para facilitar:
    df['is_fraud'] = df['anomaly_score'].map({1: 0, -1: 1})
    
    return df[df['is_fraud'] == 1]