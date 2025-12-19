import socket

def realizar_backup(nome_arquivo):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect(('127.0.0.1', 6000))
        s.send(f"GET|{nome_arquivo}\n".encode())
        
        header = s.recv(1024).decode().split('|')
        if header[0] == "OK":
            conteudo = s.recv(int(header[1]))
            with open(f"backup_{nome_arquivo}", "wb") as f:
                f.write(conteudo)
            print(f"Backup de {nome_arquivo} realizado com sucesso!")
        else:
            print(f"Erro: {header[1]}")

if __name__ == "__main__":
    realizar_backup("servicos.txt")