import socket
import time
import random

SERVER_HOST = 'localhost'
SERVER_PORT = 1883
TOPIC = 'servidor/temperatura'

def gerar_temperatura():
    return round(random.uniform(30.0, 70.0), 2)  # Gera temperatura entre 30.0 e 70.0 °C

def publicar_temperatura():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, SERVER_PORT))
        print(f"[PUBLISHER] Conectado ao broker em {SERVER_HOST}:{SERVER_PORT}")

        while True:
            temperatura = gerar_temperatura()
            mensagem = f'PUBLISH:{TOPIC}:{temperatura}'
            s.sendall(mensagem.encode())
            print(f"[PUBLISHER] Temperatura publicada: {temperatura}°C")
            time.sleep(5)  # Envia a cada 5 segundos

if __name__ == '__main__':
    publicar_temperatura()
