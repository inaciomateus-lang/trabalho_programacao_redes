import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
import socket, threading, queue, time
from datetime import datetime

# --- CONFIGURAÇÕES ---
HOST = "127.0.0.1" # Altere para o IP do Servidor se necessário
PORTA = 5000
fila_msgs = queue.Queue()
cliente = None
nome_usuario = None
tempo_ping = 0

def enviar_protocolo(comando, corpo="-", destino="ALL"):
    global tempo_ping
    if not cliente: return
    try:
        if comando == "LIST": tempo_ping = time.perf_counter()
        ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        msg = f"{comando}|{nome_usuario}|{destino}|{ts}|{corpo}\n"
        cliente.send(msg.encode())
        if comando in ["MSG", "ALERT"]:
            exibir_na_tela(f"[{datetime.now().strftime('%H:%M:%S')}] (Eu) {comando}: {corpo}\n")
            campo_msg.delete(0, 'end')
    except: CTkMessagebox(title="Erro", message="Falha no envio", icon="cancel")

def exibir_na_tela(texto):
    txt_area.configure(state="normal")
    txt_area.insert("end", texto)
    txt_area.see("end")
    txt_area.configure(state="disabled")

def thread_recepcao():
    while True:
        try:
            dados = cliente.recv(10240).decode()
            if not dados: break
            fila_msgs.put(dados)
        except: break

def monitorar_fila():
    global tempo_ping
    try:
        while True:
            m = fila_msgs.get_nowait()
            if "LIST" in m and tempo_ping > 0:
                rtt = (time.perf_counter() - tempo_ping) * 1000
                lbl_latencia.configure(text=f"Latência: {rtt:.2f} ms")
            exibir_na_tela(m + "\n")
    except queue.Empty: pass
    app.after(100, monitorar_fila)

def conectar():
    global cliente, nome_usuario
    nome = ent_nome.get().strip()
    if not nome: return
    nome_usuario = nome
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORTA))
        btn_conectar.configure(state="disabled")
        ent_nome.configure(state="disabled")
        campo_msg.configure(state="normal")
        btn_enviar.configure(state="normal")
        
        threading.Thread(target=thread_recepcao, daemon=True).start()
        monitorar_fila()
    except: CTkMessagebox(title="Erro", message="NOC Offline", icon="cancel")

# --- UI ---
app = ctk.CTk()
app.geometry("700x550")
app.title("NetOpsChat - NOC Client")

lbl_latencia = ctk.CTkLabel(app, text="Latência: -- ms")
lbl_latencia.pack(anchor="ne", padx=10)

ent_nome = ctk.CTkEntry(app, placeholder_text="Seu Login")
ent_nome.pack(pady=10)
btn_conectar = ctk.CTkButton(app, text="Conectar", command=conectar)
btn_conectar.pack()

txt_area = ctk.CTkTextbox(app, width=650, height=300, state="disabled")
txt_area.pack(pady=20)

f_acoes = ctk.CTkFrame(app)
f_acoes.pack(fill="x", padx=20)

campo_msg = ctk.CTkEntry(f_acoes, placeholder_text="Mensagem...", state="disabled")
campo_msg.pack(side="left", fill="x", expand=True, padx=5)

btn_enviar = ctk.CTkButton(f_acoes, text="MSG", width=60, command=lambda: enviar_protocolo("MSG", campo_msg.get()), state="disabled")
btn_enviar.pack(side="left", padx=2)

ctk.CTkButton(f_acoes, text="ALERT", fg_color="red", width=60, command=lambda: enviar_protocolo("ALERT", campo_msg.get())).pack(side="left", padx=2)
ctk.CTkButton(f_acoes, text="LIST", width=60, command=lambda: enviar_protocolo("LIST")).pack(side="left", padx=2)

app.mainloop()