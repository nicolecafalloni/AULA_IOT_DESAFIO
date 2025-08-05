import socket
import threading

SERVER_HOST = 'localhost'
SERVER_PORT = 1883
TOPIC = 'servidor/temperatura'

def ouvir_broker(sock):
    while True:
        data = sock.recv(1024)
        if not data:
            break
        mensagem = data.decode().strip()
        print(f"[SUBSCRIBER] Mensagem recebida: {mensagem}")

def inscrever_no_topico():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, SERVER_PORT))
        print(f"[SUBSCRIBER] Conectado ao broker em {SERVER_HOST}:{SERVER_PORT}")

        # Enviar comando de inscrição
        mensagem_subscribe = f'SUBSCRIBE:{TOPIC}'
        s.sendall(mensagem_subscribe.encode())

        # Inicia thread para ouvir publicações
        t = threading.Thread(target=ouvir_broker, args=(s,))
        t.start()

        t.join()

if __name__ == '__main__':
    inscrever_no_topico()
