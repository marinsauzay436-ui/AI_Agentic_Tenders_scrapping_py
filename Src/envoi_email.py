import os
import smtplib
from email.mime.text import MIMEText  # import manquant dans ton code
import os
import numpy as np
import MistralIA as IA



# Configuration
port = 587
smtp_server = "smtp-relay.brevo.com"
login = "c6fff4001@smtp-brevo.com"  # Votre identifiant généré par Mailtrap
password = ""  # Votre mot de passe généré par Mailtrap
password = os.environ["SMTP_PASSWORD"]

sender_email = "leprojet171@gmail.com"
receiver_email = "marinsauzay991@gmail.com"


def envoi_mail_pas_offre():
    
    # Contenu en texte brut

    text = """Bonjour,\n\n Il n'y pas pas d'offre qui correspondent à votre profil aujourd'hui \n\n Bonne journée \n\n by Mistral AI"""

    message = MIMEText(text, "plain", "utf-8")
    message["Subject"] = "Pas d'offre aujourd'hui"
    message["From"] = sender_email
    message["To"] = receiver_email

    with smtplib.SMTP(smtp_server, port) as server:
        server.starttls()
        server.login(login, password)
        server.sendmail(sender_email, receiver_email, message.as_string())

    print("Envoyé")

def envoi_mail_offre():
    data = np.load("Data/offres_pertinentes.npz")
    text = f"""Bonjour,\n\n Il y a {len(data)} offres qui correspondent à votre profil aujourd'hui \n\n"""
    with open("mail.txt", "r") as fichier:
        text  += fichier.read()
    text += """Bonne journée \n\n by Mistral AI"""

    message = MIMEText(text, "plain", "utf-8")
    message["Subject"] = f"{len(data)} Offres aujourd'hui"
    message["From"] = sender_email
    message["To"] = receiver_email

    with smtplib.SMTP(smtp_server, port) as server:
        server.starttls()
        server.login(login, password)
        server.sendmail(sender_email, receiver_email, message.as_string())

    print("Envoyé")
