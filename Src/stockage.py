#____________________________________________________________
#définition
#____________________________________________________________

import requests
from datetime import date
from openpyxl import load_workbook, Workbook
import json
import os

#____________________________________________________________
#Stockage des données
#____________________________________________________________


def donnee(id,data,date_du_jour):
    nom_dossier = "Data/Offres_BOAMP/" + date_du_jour
    if os.path.exists(nom_dossier):
        nom = "Data/Offres_BOAMP/" + date_du_jour + "/" + str(id)+".json"
    else:
        os.mkdir("Data/Offres_BOAMP/" + date_du_jour)
        nom = "Data/Offres_BOAMP/" + date_du_jour + "/" + str(id)+".json"
    with open(nom, 'w') as fichier:
        json.dump(data, fichier, indent=4)

#____________________________________________________________
#Stockage des requetes du jours
#____________________________________________________________

def historique_requete(requete_jour,date):
    nom = "C:/Documents/Projet/IAMinelis/Analyse_offre_marche_public/AI_Agentic_Tenders_scrapping_py/Data/Historique_requete/historique.txt"
    try:
        f= open(nom,"a")
        f.write(date + " : " + requete_jour + "\n")
        f.close()
    except OSError as erreur:
        print(f"Something went wrong when writing to the file {erreur}")


#____________________________________________________________
#Stockage des données triées
#____________________________________________________________


def donnee_triee(id,data,date_du_jour):
    nom_dossier = "Data/Offres_BOAMP_triee/" + date_du_jour
    if os.path.exists(nom_dossier):
        nom = "Data/Offres_BOAMP_triee/" + date_du_jour + "/" + str(id)+".json"
    else:
        os.mkdir("Data/Offres_BOAMP_triee/" + date_du_jour)
        nom = "Data/Offres_BOAMP_triee/" + date_du_jour + "/" + str(id)+".json"
    with open(nom, 'w') as fichier:
        json.dump(data, fichier, indent=4)
