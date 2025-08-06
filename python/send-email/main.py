import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuration des paramètres de l'email
expediteur_email = "test@gmail"  # Remplacez par votre email
expediteur_password = "password"  # Remplacez par votre mot de passe d'application
destinataire_email = "receive@email.com"  # Remplacez par l'email du destinataire

# Création de l'objet message
message = MIMEMultipart()
message["From"] = expediteur_email
message["To"] = destinataire_email
message["Subject"] = "Test d'envoi d'email avec Python"

# Corps du message
corps_message = """
Bonjour,

Ceci est un test d'envoi d'email avec Python.

Cordialement,
Votre nom
"""

# Ajout du corps du message
message.attach(MIMEText(corps_message, "plain"))

try:
    # Création de la connexion sécurisée
    serveur = smtplib.SMTP("smtp.gmail.com", 587)
    serveur.starttls()
    
    # Connexion au compte
    serveur.login(expediteur_email, expediteur_password)
    
    # Envoi de l'email
    texte = message.as_string()
    serveur.sendmail(expediteur_email, destinataire_email, texte)
    print("Email envoyé avec succès!")

except Exception as e:
    print(f"Une erreur s'est produite: {e}")

finally:
    # Fermeture de la connexion
    serveur.quit()
