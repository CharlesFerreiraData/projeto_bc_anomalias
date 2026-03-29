import os

def setup_environment():
    directories = [
        'data/bronze',
        'data/silver',
        'data/gold',
        'models'
    ]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Diretório criado: {directory}")

def log_step(step_name):
    print(f"--- Executando: {step_name} ---")