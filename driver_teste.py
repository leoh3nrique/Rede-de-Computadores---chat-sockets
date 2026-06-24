"""
============================================================================
 driver_teste.py  -  Teste automatico do Chat (prova de funcionamento)
----------------------------------------------------------------------------
 Sobe o servidor.py e dois cliente.py REAIS, simula uma conversa entre
 "Ana" e "Beto" e imprime na tela tudo o que cada um recebeu.
 Util para demonstrar o sistema funcionando (inclusive no video).

 Como usar:
     python3 driver_teste.py
============================================================================
"""
import subprocess, sys, time

PY = sys.executable

# 1) Sobe o servidor real
serv = subprocess.Popen([PY, "servidor.py"],
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
time.sleep(1.2)

def abrir_cliente():
    return subprocess.Popen([PY, "cliente.py"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, bufsize=1)

def escrever(proc, linha, espera=0.6):
    proc.stdin.write(linha + "\n")
    proc.stdin.flush()
    time.sleep(espera)

# 2) Abre dois clientes reais
ana = abrir_cliente();  time.sleep(0.4)
beto = abrir_cliente(); time.sleep(0.4)

# 3) Registram apelidos
escrever(ana, "Ana")
escrever(beto, "Beto")

# 4) Conversa de teste
escrever(ana, "Oi Beto, tudo certo?")
escrever(beto, "Tudo! O socket ta funcionando mesmo")
escrever(beto, "/usuarios")
escrever(ana, "/privado Beto isso aqui so voce ve")
escrever(ana, "/sair")
time.sleep(0.5)
escrever(beto, "/sair")
time.sleep(0.5)

# 5) Encerra e coleta as saidas
for p in (ana, beto):
    try: p.stdin.close()
    except Exception: pass
    try: p.wait(timeout=3)
    except Exception: p.kill()
serv.terminate()

print("########## TELA DO CLIENTE DA ANA ##########")
print(ana.stdout.read())
print("########## TELA DO CLIENTE DO BETO ##########")
print(beto.stdout.read())
print("########## LOG DO SERVIDOR ##########")
try:
    print(serv.stdout.read())
except Exception:
    pass
