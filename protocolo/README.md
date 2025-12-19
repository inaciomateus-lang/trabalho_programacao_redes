!# NetOpsChat - Sistema de Monitoramento e Chat NOC

Este projeto consiste em um ecossistema de monitoramento de rede dividido em duas partes: um sistema de chat/alertas via TCP (Parte 1) e ferramentas de automação para diagnóstico de rede (Parte 2).

## 🚀 Como Executar

### Pré-requisitos
* Python 3.x instalado.
* Biblioteca CustomTkinter: `pip install customtkinter CTkMessagebox`

### Ordem de Execução Recomendada

1. **Inicie o Servidor NOC:**
   - Navegue até a pasta `automacao_servidor`.
   - Execute: `python servidor.py`
   - O servidor ficará ouvindo na porta **5000**.

2. **Inicie o Cliente do Operador:**
   - Navegue até a pasta `automacao_cliente`.
   - Execute: `python cliente.py`
   - Digite seu nome e conecte-se para visualizar as mensagens e alertas em tempo real.

3. **Execute os Scripts de Automação:**
   Com o servidor e cliente rodando, você pode executar qualquer script na pasta `automacao_cliente` para gerar alertas automáticos:
   - `scanner_hosts.py`: Scaneia IPs ativos.
   - `monitor_portas.py`: Verifica serviços (Web, SSH, etc).
   - `monitor_latencia.py`: Mede o RTT e perda de pacotes.

4. **Sistema de Backup (Porta 6000):**
   - Execute `servidor_backup.py` e, em seguida, utilize o `cliente_backup.py` para solicitar arquivos.

## 🛠️ Tecnologias Utilizadas
* **Sockets TCP**: Comunicação cliente-servidor.
* **Threading**: Processamento paralelo para evitar travamento de interface.
* **CustomTkinter**: Interface gráfica moderna para o operador.