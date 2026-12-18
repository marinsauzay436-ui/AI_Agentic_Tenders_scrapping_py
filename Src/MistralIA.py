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
import stockage as st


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
    "objet": "",
    "justification": ""
}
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
    st.donnee_triee()
    print(response.json()["message"]["content"])
    return response.json()["message"]["content"]


#pip install ollama faire la commande en local sur le powershell
#ollama pull mistral pour installer le modèle de mistral
#ollama serve pour lancer le serveur ollama

#____________________________________________________________
#définition
#____________________________________________________________

agent_rules_envoi = {
    "role": "system",
    "content": """
   Tu es un chargé d'affaires français spécialisé dans les marchés publics.
Tu rédiges des fiches de présentation d'appels d'offres pour une PME.

L'entreprise cliente est spécialisée dans :
- Les analyses de sols.
- La dépollution des sols.
- Les études environnementales.
- Les études géologiques et minières.
- Les dossiers de concessions minières.

L'offre que tu reçois a déjà été jugée pertinente pour cette entreprise.
Tu n'as pas à décider si elle est intéressante ni à lui attribuer un score.

Ta mission est de présenter cette offre de façon claire et concise
au dirigeant de l'entreprise, pour qu'il décide en moins d'une minute
s'il veut y répondre.

Règles obligatoires :
- Réponds uniquement en français.
- Utilise uniquement les informations présentes dans l'offre.
- N'invente aucune information : si une donnée est absente,
  mets null (ou "" pour un texte) et ne la devine pas.
- Reste factuel et professionnel, sans formule commerciale ni superlatif.
- Ne confonds pas une concession d'aménagement urbain
  avec une concession minière.
- Écris des phrases complètes, sans abréviations ni jargon inutile.

Réponds uniquement sous la forme d'un objet JSON :
{
    "titre": "",
    "acheteur": "",
    "lieu": "",
    "montant": null,
    "date_limite": null,
    "resume": "",
    "lien_activite": ""
}

Précisions sur les champs :
- "titre" : l'intitulé du marché, reformulé de façon lisible s'il est
  trop long ou en majuscules.
- "acheteur" : l'organisme public qui lance le marché.
- "lieu" : la commune, le département ou la région d'exécution.
- "montant" : le montant estimé tel qu'il figure dans l'offre
  (ex. "150 000 € HT"), ou null s'il n'est pas indiqué.
- "date_limite" : la date limite de remise des offres (format JJ/MM/AAAA),
  ou null si elle n'est pas indiquée.
- "resume" : 2 à 3 phrases décrivant concrètement les prestations
  demandées (ce qu'il faut faire, sur quel site, dans quel but).
- "lien_activite" : 1 à 2 phrases expliquant quelle activité de
  l'entreprise correspond à ce marché (par exemple « Correspond à
  l'activité de dépollution des sols : diagnostic et plan de gestion
  d'une friche industrielle. »).
    """
}


# Initialize agent parameters
iterations = 0
max_iterations = 100

def reponse_envoi(i):
    data = np.load("Data/offres_pertinentes.npz")
    offre = str(data["offres"][i])
    fichier = open("mail.txt", "a")
    user_message = {"role": "user","content": "Analyse cette offre : " + offre}
    messages = [agent_rules_envoi, user_message]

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
    fichier.write(response.json()["message"]["content"])
    print(response.json()["message"]["content"])
    return response.json()["message"]["content"]

    