import socket
from datetime import datetime

def enviar_alerta_noc(servico, ip, porta):
    try:
        with socket.create_connection(("127.0.0.1", 5000), timeout=2) as s:
            ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
            msg = f"ALERT|Monitor_Portas|noc|{ts}|FALHA CRITICA: Servico {servico} ({ip}:{porta}) offline!\n"
            s.sendall(msg.encode())
    except: pass

def monitorar():
    try:
        with open("servicos.txt", "r") as f:
            for linha in f:
                nome, ip, porta = linha.strip().split(';')
                try:
                    with socket.create_connection((ip, int(porta)), timeout=3):
                        print(f"[OK] {nome} ({ip}:{porta})")
                except:
                    print(f"[FALHA] {nome} ({ip}:{porta})")
                    enviar_alerta_noc(nome, ip, porta)
    except FileNotFoundError:
        print("Erro: Arquivo servicos.txt nao encontrado.")

if __name__ == "__main__":
    monitorar()