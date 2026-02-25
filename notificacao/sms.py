from notificacao import Notificacao

class SMS(Notificacao):
    def enviar(self, mensagem):
        print(f"Enviando SMS: {mensagem}")