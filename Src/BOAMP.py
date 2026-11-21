#pip install openpyxl pour écrire dans un fichier excel


#____________________________________________________________
#définition
#____________________________________________________________

import requests
from datetime import date
from openpyxl import load_workbook, Workbook
import json
from . import stockage as st
import signal
import time
#____________________________________________________________
#définition des variables
#____________________________________________________________

offres_BOAMP = {}
tabid = []
offset = 0

#____________________________________________________________
#Récupération des offres
#____________________________________________________________

#response_API = requests.get('https://www.boamp.fr/api/explore/v2.1/catalog/datasets/boamp/records?limit=100',params) #commande get permet d'obtenir les offres du site
#print(response_API.status_code) #permet de consulter l'état de la connection API
#offres_BOAMP = response_API.json() #stock les données BOAMP dans un dictionnaire
#for i in offres_BOAMP.items():
#    print(i)
#print(len(offres_BOAMP))

#____________________________________________________________
#Gestion des erreurs
#____________________________________________________________

def gestion_erreur(status_code):
    if(status_code == 200):
        return "Ok"
    if(status_code == 201):
        return "Ok"
    if(status_code == 400):
        print("Le serveur ne peut pas traiter la requête")
        return "Le serveur ne peut pas traiter la requête"
    if(status_code == 401):
        print("L'authentification est requise")
        return "L'authentification est requise"
    if(status_code == 404):
        print("La ressource demandée n'a pas été trouvée")
        return "La ressource demandée n'a pas été trouvée"
    if(status_code == 500):
        print("Le serveur a rencontré une condition inattendue")
        return "Le serveur a rencontré une condition inattendue"
    else:
        print("erreur inconnue")
        return "erreur inconnue"

    
#____________________________________________________________
#Tri
#____________________________________________________________


def recuperation_offre_date(date_du_jour):
    print("debut recup offre")
    offset = 0
    compt = 0
    where = f"dateparution = date'{date_du_jour}'"
    params = {"where": where, "order_by": "idweb", "offset": offset}
    response_API = requests.get('https://www.boamp.fr/api/explore/v2.1/catalog/datasets/boamp/records?limit=100',params) #commande get permet d'obtenir les offres du site
    
    if(gestion_erreur(response_API.status_code) == "Ok"):

        offres_BOAMP = response_API.json() #stock les données BOAMP dans un dictionnaire
        liste_offre = offres_BOAMP["results"]
        nombre_offre_du_jour = offres_BOAMP["total_count"]
        
        while offset<nombre_offre_du_jour:

            params = {"where": where, "order_by": "idweb", "offset": offset}
            response_API = requests.get('https://www.boamp.fr/api/explore/v2.1/catalog/datasets/boamp/records?limit=100',params) #commande get permet d'obtenir les offres du site
            offres_BOAMP = response_API.json() #stock les données BOAMP dans un dictionnaire
            liste_offre = offres_BOAMP["results"]
            offset += 100
            print(offset)
            for i in range(len(liste_offre)):
      
                offre = liste_offre[i]
                id = offre["idweb"]
                if id not in tabid:
                    tabid.append(id)
                    st.donnee(id,liste_offre,date_du_jour)
        if(nombre_offre_du_jour == 0):
            print("Pas d'offres aujourd'hui")
            return "Pas d'offres aujourd'hui"
    else:
        return gestion_erreur(response_API.status_code)

    return "Bonne execution"



