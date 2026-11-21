from Src import stockage as st
import os

def test_donnee():
    date_du_jour = "2026-11-20"
    nom_dossier = "C:/Documents/Projet/IAMinelis/Analyse_offre_marche_public/AI_Agentic_Tenders_scrapping_py/Data/Offres_BOAMP/" + date_du_jour
    assert os.path.abspath(nom_dossier) == r"C:\Documents\Projet\IAMinelis\Analyse_offre_marche_public\AI_Agentic_Tenders_scrapping_py\Data\Offres_BOAMP\2026-11-20"
