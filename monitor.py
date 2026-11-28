import threading

class Monitor:

    def __init__(self):
        self.estoque = 0
        self.condicao = threading.Condition()

    def adicionar(self):
        with self.condicao:
            while self.estoque == 4:
                print("Estoque cheio! Aguardando...")
                self.condicao.wait()

            self.estoque += 1
            print("Produto adicionado:", self.estoque)

            self.condicao.notify_all()

    def retirar(self):
        with self.condicao:
            while self.estoque == 0:
                print("Estoque vazio! Aguardando...")
                self.condicao.wait()

            self.estoque -= 1
            print("Produto retirado:", self.estoque)

            self.condicao.notify_all()


monitor = Monitor()

def produtor():
    for i in range(3):
        monitor.adicionar()

def consumidor():
    for i in range(3):
        monitor.retirar()


t1 = threading.Thread(target=produtor)
t2 = threading.Thread(target=consumidor)

t1.start()
t1.join()

print()

t2.start()
t2.join()
print()

print("Programa finalizado!")