# Especificação do Protocolo NetOpsChat v1.0

O protocolo utiliza conexões TCP persistentes e mensagens baseadas em texto simples codificadas em UTF-8.

## 📋 Formato da Mensagem
Cada mensagem deve seguir a estrutura de campos separados por pipe (`|`) e finalizar com uma quebra de linha (`\n`):

`COMANDO|ORIGEM|DESTINO|TIMESTAMP|CORPO`

### Descrição dos Campos:
* **COMANDO**: Tipo da operação (`MSG`, `ALERT`, `LIST`, `EXIT`).
* **ORIGEM**: Nome do usuário ou script que envia a mensagem.
* **DESTINO**: Nome do destinatário específico ou `ALL` para transmissão geral.
* **TIMESTAMP**: Data e hora no formato ISO8601 (`YYYY-MM-DDTHH:MM:SS`).
* **CORPO**: Conteúdo da mensagem ou descrição do alerta.

## ⚙️ Regras de Tratamento
1. **Mensagens mal formatadas**: O servidor ignora mensagens que não possuam os 5 campos obrigatórios.
2. **Logs de Alerta**: Toda mensagem com comando `ALERT` é salva permanentemente no arquivo `alertas_noc.txt` no servidor.
3. **Comando LIST**: O servidor responde com uma lista de todos os usuários autenticados no momento.
4. **Desconexão**: O comando `EXIT` encerra graciosamente o socket do cliente.

## 📧 Exemplos de Mensagens Válidas
* **Chat Comum:** `MSG|tecnico_ruan|ALL|2025-12-19T10:00:00|Verificando roteador central.`
* **Alerta de Robô:** `ALERT|scanner_01|noc|2025-12-19T10:05:00|Host 10.0.0.5 OFFLINE.`
* **Pedido de Lista:** `LIST|tecnico_ruan|SERVER|2025-12-19T10:10:00|-`