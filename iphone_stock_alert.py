import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

# ---------------- CONFIGURAÇÃO ----------------
URL = "https://www.vodafone.pt/loja/telemoveis/apple/iphone-17-pro-max-5g.html?color=azul%20escuro&storage=256&paymentType=cv&segment=consumer"
INTERVALO = 60 * 10  # 10 minutos

# Coloca aqui o teu email e senha (palavra-passe de aplicação do Gmail)
EMAIL_ORIGEM = "teuemail@gmail.com"       # substitui pelo teu Gmail
SENHA_EMAIL = "tua_senha_aqui"          # substitui pela palavra-passe de aplicação
EMAIL_DESTINO = "joaompcacador@gmail.com"  # e-mail que recebe o alerta
# ------------------------------------------------

def verificar_disponibilidade():
    resposta = requests.get(URL)
    sopa = BeautifulSoup(resposta.text, "html.parser")

    if "Indisponível" not in sopa.text:
        return True
    return False


def enviar_email():
    msg = MIMEMultipart()
    msg["From"] = EMAIL_ORIGEM
    msg["To"] = EMAIL_DESTINO
    msg["Subject"] = "📱 iPhone 17 Pro Max 256GB já disponível na Vodafone!"

    corpo = f"O iPhone 17 Pro Max 256GB Azul Escuro está disponível!\nCompra já: {URL}"
    msg.attach(MIMEText(corpo, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as servidor:
            servidor.starttls()
            servidor.login(EMAIL_ORIGEM, SENHA_EMAIL)
            servidor.send_message(msg)
        print("✅ Email enviado com sucesso!")
    except Exception as e:
        print(f"❌ Falha ao enviar e-mail: {e}")


if __name__ == "__main__":
    print("🔍 Monitor de stock iniciado...")
    while True:
        try:
            disponivel = verificar_disponibilidade()
            if disponivel:
                print("✅ Produto disponível! Enviando e-mail...")
                enviar_email()
                break  # pára após enviar email
            else:
                print("⏳ Ainda indisponível. Próxima verificação em alguns minutos...")
        except Exception as e:
            print(f"❌ Erro durante a verificação: {e}")

        time.sleep(INTERVALO)
