import socket
import time
from datetime import datetime

def medir_qualidade(host, porta=80, tentativas=5):
    latencias = []
    falhas = 0
    
    print(f"Monitorando {host}...")
    for _ in range(tentativas):
        inicio = time.perf_counter()
        try:
            with socket.create_connection((host, porta), timeout=2):
                fim = time.perf_counter()
                latencias.append((fim - inicio) * 1000)
        except:
            falhas += 1
        time.sleep(0.5)

    media = sum(latencias) / len(latencias) if latencias else 0
    maxima = max(latencias) if latencias else 0
    perda_perc = (falhas / tentativas) * 100

    print(f"\nHost: {host}\nTentativas: {tentativas}")
    print(f"Latencia media: {media:.2f} ms\nLatencia maxima: {maxima:.2f} ms")
    print(f"Perda: {perda_perc}% ({falhas} de {tentativas})")

    if perda_perc > 40:
        # Enviar alerta para o seu servidor da Parte 1 aqui...
        print("!!! ALERTA: Perda de pacotes elevada !!!")

if __name__ == "__main__":
    medir_qualidade("google.com")