# Chat Multiusuário em Rede (Sockets TCP)

Trabalho de **Redes de Computadores**. Aplicação de **chat em rede** na qual vários usuários se conectam a um servidor central e trocam mensagens em tempo real. A comunicação é feita com **sockets TCP** em **Python 3**.

## 📌 Descrição

O sistema segue o modelo **cliente-servidor**:

- **`servidor.py`** — escuta em um IP/porta, aceita vários clientes ao mesmo tempo (uma *thread* por cliente) e retransmite (*broadcast*) as mensagens recebidas para todos os conectados.
- **`cliente.py`** — programa executado por cada usuário; conecta ao servidor e usa duas threads, uma para **receber** e outra para **enviar** mensagens.

Escolhemos o **TCP** por garantir entrega **confiável e ordenada** das mensagens — comportamento ideal para um chat.

## ✅ Requisitos

- Python 3.7 ou superior
- Nenhuma biblioteca externa (apenas módulos padrão: `socket`, `threading`, `datetime`)

## ▶️ Como executar

**1. Inicie o servidor** (deixe o terminal aberto):

```bash
python3 servidor.py
```

**2. Conecte um ou mais clientes** (um terminal por usuário):

```bash
python3 cliente.py
```

Digite um **apelido** quando solicitado e comece a conversar.

> Para conectar de **outra máquina** na mesma rede, edite no `cliente.py` a linha
> `HOST = "127.0.0.1"`, trocando pelo IP da máquina que roda o servidor
> (ex.: `HOST = "192.168.0.15"`).

## 💬 Comandos do chat

| Comando | Função |
|---|---|
| *(texto normal)* | Envia mensagem para todos |
| `/usuarios` | Lista os usuários online |
| `/privado <nome> <msg>` | Mensagem privada para um usuário |
| `/sair` | Sai do chat |

## 📄 Documentação

O arquivo **`Documentacao_Chat_Sockets.pdf`** contém a documentação completa e o manual do usuário.

## 👤 Aluno

- Leonardo Henrique Gomes Tiburcio — SC3014894
