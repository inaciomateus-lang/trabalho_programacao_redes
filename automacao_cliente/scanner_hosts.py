import subprocess
import socket
import platform
import time
from datetime import datetime

# --- CONFIGURAÇÃO DE INTEGRAÇÃO (PARTE 1) ---
USAR_INTEGRACAO_CHAT = True
HOST_CHAT = "127.0.0.1" # Mude para o IP do seu servidor NOC
PORTA_CHAT = 5000
NOME_SCANNER = "scanner_automacao"

def enviar_alerta_noc(ip_offline):
    """Envia um alerta para o servidor de chat caso um host esteja offline"""
    if not USAR_INTEGRACAO_CHAT: return
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.settimeout(2)
        cliente.connect((HOST_CHAT, PORTA_CHAT))
        
        ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        # Formato: COMANDO|ORIGEM|DESTINO|TIMESTAMP|CORPO
        alerta = f"ALERT|{NOME_SCANNER}|noc|{ts}|Host {ip_offline} nao respondeu ao scan!\n"
        cliente.send(alerta.encode())
        cliente.close()
    except:
        print(f"  [!] Nao foi possivel enviar alerta ao NOC para o IP {ip_offline}")

def ping_host(ip):
    """Realiza um ping no host de acordo com o Sistema Operacional"""
    # -n no Windows, -c no Linux/Mac
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    comando = ['ping', param, '1', '-w', '1000', ip]
    
    try:
        resultado = subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return resultado.returncode == 0
    except:
        return False

def scan_faixa(inicio, fim):
    """Varre uma faixa simples de IPs finais no mesmo prefixo"""
    prefixo = ".".join(inicio.split('.')[:-1]) + "."
    id_inicio = int(inicio.split('.')[-1])
    id_fim = int(fim.split('.')[-1])
    
    hosts_ativos = []
    print(f"\n[*] Iniciando scan em {prefixo}{id_inicio} ate {id_fim}...\n")

    for i in range(id_inicio, id_fim + 1):
        ip_alvo = f"{prefixo}{i}"
        print(f"Verificando {ip_alvo}...", end="\r")
        
        if ping_host(ip_alvo):
            hosts_ativos.append(ip_alvo)
            print(f"[+] Host {ip_alvo} ATIVO    ")
        else:
            print(f"[-] Host {ip_alvo} OFFLINE  ")
            enviar_alerta_noc(ip_alvo)
            
    return hosts_ativos

# --- EXECUÇÃO ---
if __name__ == "__main__":
    faixa = input("Digite a faixa de IPs (ex: 192.168.0.1-10): ")
    try:
        base, fim_faixa = faixa.split('-')
        inicio_ip = base.strip()
        fim_id = fim_faixa.strip()
        
        # Se o usuário digitar apenas o número final (ex: 10), completa o IP
        if "." not in fim_id:
            prefixo = ".".join(inicio_ip.split('.')[:-1]) + "."
            fim_ip = f"{prefixo}{fim_id}"
        else:
            fim_ip = fim_id

        inicio_t = time.time()
        ativos = scan_faixa(inicio_ip, fim_ip)
        tempo_total = time.time() - inicio_t

        # --- RESULTADOS ---
        print("\n" + "="*30)
        print(f"Relatorio de Scan:")
        print(f"Hosts Ativos: {len(ativos)}")
        for h in ativos:
            print(f" -> {h}")
        print(f"Tempo total: {tempo_total:.2f}s")
        print("="*30)

        # Gravação em arquivo
        with open("hosts_ativos.txt", "w") as f:
            f.write(f"Scan realizado em: {datetime.now()}\n")
            f.writelines([f"{ip}\n" for ip in ativos])
            
    except Exception as e:
        print(f"\n[!] Erro no formato da entrada: {e}")