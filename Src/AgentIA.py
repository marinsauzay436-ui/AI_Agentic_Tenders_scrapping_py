
#pip install ollama faire la commande en local sur le powershell
#ollama pull mistral pour installer le modèle de mistral
#ollama serve pour lancer le serveur ollama

#____________________________________________________________
#définition
#____________________________________________________________

import requests
from datetime import date
import Calcul_Date as Cd

#____________________________________________________________
#définition des variables
#____________________________________________________________



#____________________________________________________________
#connection au modele mistral en local
#____________________________________________________________

response = requests.post(
    'http://localhost:11434/api/generate',
    json={
        'model': 'mistral',
        'prompt': 'Explain how quantum computing works in simple terms.',
        'stream': False
    }
)


#____________________________________________________________
#connection au modele mistral en local
#____________________________________________________________
