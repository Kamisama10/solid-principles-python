from notificacao import Notificacao

class Email(Notificacao):
    def enviar(self, mensagem):
        print(f"Enviando EMAIL: {mensagem}")