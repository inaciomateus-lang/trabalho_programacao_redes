import socket
import threading
from datetime import datetime

# --- CONFIGURAÇÕES ---
HOST = '0.0.0.0'
PORTA = 5000
LOG_FILE = "alertas_noc.txt"

clientes_conectados = {} # {nome: socket}
lock = threading.Lock() # Garante thread-safety no dicionário

def registrar_log(mensagem):
    """Registra alertas em arquivo .txt conforme requisito"""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{ts}] {mensagem}\n")
    print(f"LOG: {mensagem}")

def broadcast(msg, remetente):
    with lock:
        for nome, soc in clientes_conectados.items():
            if nome != remetente:
                try: soc.send(msg.encode())
                except: pass

def enviar_direto(msg, destino):
    with lock:
        soc = clientes_conectados.get(destino)
        if soc:
            try:
                soc.send(msg.encode())
                return True
            except: return False
        return False

def handle_client(conn, addr):
    nome_cliente = None
    try:
        while True:
            dados = conn.recv(10240).decode()
            if not dados: break
            
            # Protocolo: COMANDO|ORIGEM|DESTINO|TIMESTAMP|CORPO
            partes = dados.strip().split('|')
            if len(partes) < 5: continue
            
            cmd, origem, dest, ts, corpo = partes
            
            if nome_cliente is None:
                nome_cliente = origem
                with lock: clientes_conectados[nome_cliente] = conn
                registrar_log(f"SISTEMA: {nome_cliente} ({addr}) conectado.")

            if cmd == "MSG":
                if dest == "ALL": broadcast(f"[{ts}] ({origem} -> ALL) MSG: {corpo}", origem)
                else: enviar_direto(f"[{ts}] ({origem} -> {dest}) MSG: {corpo}", dest)
            
            elif cmd == "ALERT":
                registrar_log(f"ALERT de {origem} para {dest}: {corpo}")
                broadcast(f"[{ts}] ({origem} -> ALL) ALERT: {corpo}", None) # Alerta vai para todos
                conn.send(f"ACK|SERVER|{origem}|{ts}|Alerta recebido pelo NOC.\n".encode())

            elif cmd == "LIST":
                with lock: lista = ", ".join(clientes_conectados.keys())
                conn.send(f"LIST|SERVER|{origem}|{ts}|Online: {lista}\n".encode())

            elif cmd == "EXIT": break
    except: pass
    finally:
        if nome_cliente:
            with lock: clientes_conectados.pop(nome_cliente, None)
            registrar_log(f"SISTEMA: {nome_cliente} saiu.")
        conn.close()

def iniciar():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORTA))
    srv.listen()
    print(f"[*] Servidor NOC rodando na porta {PORTA}...")
    while True:
        c, a = srv.accept()
        threading.Thread(target=handle_client, args=(c, a), daemon=True).start()

if __name__ == "__main__": iniciar()