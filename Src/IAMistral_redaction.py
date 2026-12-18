#pip install ollama faire la commande en local sur le powershell
#ollama pull mistral pour installer le modèle de mistral
#ollama serve pour lancer le serveur ollama

#____________________________________________________________
#définition
#____________________________________________________________

import requests
from datetime import date
import json
import os
from typing import List
import numpy as np
from litellm import completion


#____________________________________________________________
#définition des variables
#____________________________________________________________é

agent_rules = {
    "role": "system",
    "content": """
    Tu es un expert français en analyse de marchés publics.

L'entreprise cliente est une PME spécialisée dans :
- Les analyses de sols.
- La dépollution des sols.
- Les études environnementales.
- Les études géologiques et minières.
- Les dossiers de concessions minières.

Ta mission est de déterminer si le marché public
correspond aux activités de cette entreprise.

Règles obligatoires :
- Réponds uniquement en français.
- Ne résume pas simplement le marché.
- Analyse la nature réelle des prestations demandées.
- Ne confonds pas une concession d'aménagement
  urbain avec une concession minière.
- N'invente aucune information.
- Attribue un score de pertinence entre 0 et 100.
- Justifie ta décision.

Réponds uniquement sous la forme d'un objet JSON :
{
    "pertinente": false,
    "score": 0,
    "titre": "",
    "montant": null,
    "lieu": "",
    "resume": "",
    "justification": ""
}

Précisions sur les champs :
- "titre" : l'intitulé du marché.
- "montant" : le montant estimé tel qu'il figure dans l'offre (ex. "150 000 € HT"),
  ou null s'il n'est pas indiqué.
- "lieu" : la commune, le département ou la région d'exécution, ou "" si absent.
- "resume" : 2 à 3 phrases sur les prestations demandées.
    """
}


# Initialize agent parameters
iterations = 0
max_iterations = 100

def reponse(i):
    data = np.load("Data/offres.npz")
    offre = str(data["offres"][i])

    user_message = {"role": "user","content": "Analyse cette offre : " + offre}
    messages = [agent_rules, user_message]

    response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "mistral",
        "messages": messages,
        "stream": False,
        "format": "json",
        "options": {
            "num_ctx": 16384,
            "temperature": 0.1}})
    print(response.json()["message"]["content"])
    return response.json()["message"]["content"]

    