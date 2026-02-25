from email import Email
from sms import SMS

def notificar(servico_notificacao, mensagem):
    servico_notificacao.enviar(mensagem)

email = Email()
sms = SMS()

notificar(email, "Sua fatura venceu")
notificar(sms, "Seu código é 1234")