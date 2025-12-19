import socket
import os

def iniciar_backup_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 6000))
    server.listen(1)
    print("Servidor de Backup aguardando na porta 6000...")

    while True:
        conn, addr = server.accept()
        try:
            requisicao = conn.recv(1024).decode().strip() # Formato: GET|arquivo
            if requisicao.startswith("GET|"):
                nome_arq = requisicao.split("|")[1]
                if os.path.exists(nome_arq):
                    tam = os.path.getsize(nome_arq)
                    conn.send(f"OK|{tam}\n".encode())
                    with open(nome_arq, "rb") as f:
                        conn.sendall(f.read())
                else:
                    conn.send("ERR|Arquivo nao encontrado\n".encode())
        finally:
            conn.close()

if __name__ == "__main__":
    iniciar_backup_server()