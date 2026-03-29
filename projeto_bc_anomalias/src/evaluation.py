from sklearn.metrics import classification_report, average_precision_score

def evaluate_model(y_true, y_pred, y_scores):
    # Relatório detalhado com Precision e Recall
    report = classification_report(y_true, y_pred)
    
    # AUPRC (Area Under the Precision-Recall Curve) 
    # É a melhor métrica para fraudes bancárias
    auprc = average_precision_score(y_true, y_scores)
    
    print("Relatório de Performance:")
    print(report)
    print(f"AUPRC: {auprc:.4f}")