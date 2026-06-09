import smtplib
import json
from pathlib import Path
from email.message import EmailMessage

class AmazonNotification:
    def enviarEmail(self,destinatario, assunto, mensagem) -> bool:
        try:
            email = EmailMessage()
            config_path = Path(__file__).resolve().parent.parent.parent / "config.json"

            with open(config_path, "r", encoding="utf-8") as arquivo:
                config = json.load(arquivo)

            emailEnvio = config["email"]
            senha = config["senha"]

            email["From"] = emailEnvio
            email["To"] = destinatario
            email["Subject"] = assunto
            email.set_content(mensagem)

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                smtp.login(emailEnvio, senha)
                smtp.send_message(email)
            print("Email Enviado")
            return True
        except Exception as erro:
            print(f"Erro ao enviar e-mail: {erro}")
            return False