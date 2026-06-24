import socket
import threading
import sys

# ---------------------------------------------------------------------------
# CONFIGURACOES DO CLIENTE
# ---------------------------------------------------------------------------
# HOST: endereco do servidor.
#   - "127.0.0.1" (localhost): servidor e cliente na MESMA maquina.
#   - Em rede local, troque pelo IP da maquina do servidor (ex.: "192.168.0.15").
HOST = "127.0.0.1"
PORTA = 5000           # Deve ser a MESMA porta configurada no servidor
TAMANHO_BUFFER = 4096  # Quantidade maxima de bytes lidos por vez

encerrar = False


def receber_mensagens(conexao):
    global encerrar
    while not encerrar:
        try:
            dados = conexao.recv(TAMANHO_BUFFER)
        except OSError:
            break

        if not dados:
            print("\n[Conexao encerrada pelo servidor.]")
            encerrar = True
            break

        print(dados.decode("utf-8"), end="")


def main():
    global encerrar

    conexao = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        conexao.connect((HOST, PORTA))
    except ConnectionRefusedError:
        print("Nao foi possivel conectar em " + HOST + ":" + str(PORTA))
        print("Verifique se o servidor (servidor.py) esta em execucao.")
        sys.exit(1)

    print("Conectado ao servidor de chat em " + HOST + ":" + str(PORTA))

    t = threading.Thread(target=receber_mensagens, args=(conexao,), daemon=True)
    t.start()

    try:
        while not encerrar:
            try:
                texto = input()
            except EOFError:
                texto = "/sair"

            if encerrar:
                break

            try:
                conexao.sendall(texto.encode("utf-8"))
            except OSError:
                print("[Erro ao enviar. Conexao perdida.]")
                break

            if texto.strip() == "/sair":
                encerrar = True
                break
    except KeyboardInterrupt:
        try:
            conexao.sendall("/sair".encode("utf-8"))
        except OSError:
            pass
        encerrar = True

    conexao.close()
    print("Voce saiu do chat.")


if __name__ == "__main__":
    main()
