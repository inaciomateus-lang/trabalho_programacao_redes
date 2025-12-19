import socket

def check_local():
    portas_criticas = [22, 80, 5000, 5432]
    print(f"--- Relatorio de Verificacao Local ---")
    
    for porta in portas_criticas:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex(('127.0.0.1', porta))
            status = "OK" if result == 0 else "FALHA"
            print(f"Porta {porta}: {status}")

if __name__ == "__main__":
    check_local()