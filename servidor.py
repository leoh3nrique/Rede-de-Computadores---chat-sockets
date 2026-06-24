import socket
import threading
import datetime

# ---------------------------------------------------------------------------
# CONFIGURACOES DO SERVIDOR
# ---------------------------------------------------------------------------
# HOST = "0.0.0.0" aceita conexoes de qualquer interface de rede da maquina.
# Para testar em um unico computador, o cliente pode usar "127.0.0.1".
HOST = "0.0.0.0"
PORTA = 5000           # Porta TCP onde o servidor vai escutar
TAMANHO_BUFFER = 4096  # Quantidade maxima de bytes lidos por vez

clientes = {}
trava = threading.Lock()


def horario():
    return datetime.datetime.now().strftime("[%H:%M:%S]")


def enviar(conexao, mensagem):
    try:
        conexao.sendall(mensagem.encode("utf-8"))
    except OSError:
        pass


def broadcast(mensagem, remetente=None):
    with trava:
        for conexao in list(clientes.keys()):
            if conexao is not remetente:
                enviar(conexao, mensagem)


def lista_usuarios():
    with trava:
        nomes = list(clientes.values())
    return "Usuarios online (" + str(len(nomes)) + "): " + ", ".join(nomes)


def remover_cliente(conexao):
    with trava:
        apelido = clientes.pop(conexao, None)
    try:
        conexao.close()
    except OSError:
        pass
    if apelido:
        print(horario() + " " + apelido + " desconectou.")
        broadcast(horario() + " *** " + apelido + " saiu do chat. ***\n")


def tratar_cliente(conexao, endereco):
    print(horario() + " Nova conexao de " + str(endereco))

    enviar(conexao, "Digite seu apelido (nome de usuario): ")
    try:
        apelido = conexao.recv(TAMANHO_BUFFER).decode("utf-8").strip()
    except OSError:
        conexao.close()
        return

    if not apelido:
        apelido = "Usuario_" + str(endereco[1])

    with trava:
        base = apelido
        contador = 1
        while apelido in clientes.values():
            contador += 1
            apelido = base + "_" + str(contador)
        clientes[conexao] = apelido

    enviar(conexao,
           "\n=== Bem-vindo(a) ao chat, " + apelido + "! ===\n"
           "Comandos disponiveis:\n"
           "  /usuarios            -> lista quem esta online\n"
           "  /privado <nome> <msg>-> mensagem privada para um usuario\n"
           "  /sair                -> sair do chat\n"
           "Digite sua mensagem e pressione Enter.\n\n")

    print(horario() + " " + apelido + " entrou no chat.")
    broadcast(horario() + " *** " + apelido + " entrou no chat. ***\n",
              remetente=conexao)

    while True:
        try:
            dados = conexao.recv(TAMANHO_BUFFER)
        except OSError:
            break

        if not dados:
            break

        texto = dados.decode("utf-8").strip()
        if not texto:
            continue

        if texto == "/sair":
            enviar(conexao, "Voce saiu do chat. Ate logo!\n")
            break

        elif texto == "/usuarios":
            enviar(conexao, horario() + " " + lista_usuarios() + "\n")
            continue

        elif texto.startswith("/privado"):
            partes = texto.split(" ", 2)
            if len(partes) < 3:
                enviar(conexao, "Uso correto: /privado <nome> <mensagem>\n")
                continue
            destino_nome = partes[1]
            mensagem_priv = partes[2]

            destino_conexao = None
            with trava:
                for c, nome in clientes.items():
                    if nome == destino_nome:
                        destino_conexao = c
                        break

            if destino_conexao is None:
                enviar(conexao,
                       "Usuario '" + destino_nome + "' nao encontrado.\n")
            else:
                enviar(destino_conexao,
                       horario() + " [PRIVADO de " + apelido + "]: "
                       + mensagem_priv + "\n")
                enviar(conexao,
                       horario() + " [PRIVADO para " + destino_nome + "]: "
                       + mensagem_priv + "\n")
            continue

        mensagem_formatada = horario() + " " + apelido + ": " + texto + "\n"
        print(mensagem_formatada, end="")
        broadcast(mensagem_formatada, remetente=conexao)

    remover_cliente(conexao)


def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORTA))
    servidor.listen()

    print("============================================")
    print(" Servidor de Chat iniciado!")
    print(" Escutando em " + HOST + ":" + str(PORTA))
    print(" Pressione Ctrl+C para encerrar.")
    print("============================================")

    try:
        while True:
            conexao, endereco = servidor.accept()
            t = threading.Thread(
                target=tratar_cliente,
                args=(conexao, endereco),
                daemon=True
            )
            t.start()
    except KeyboardInterrupt:
        print("\nEncerrando o servidor...")
    finally:
        with trava:
            for c in list(clientes.keys()):
                try:
                    c.close()
                except OSError:
                    pass
        servidor.close()
        print("Servidor encerrado.")


if __name__ == "__main__":
    main()
