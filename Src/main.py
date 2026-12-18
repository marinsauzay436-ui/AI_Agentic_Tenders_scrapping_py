from . import BOAMP as bp
from . import Calcul_Date as cd
from . import stockage as st
from datetime import date
import multiprocessing.pool
from . import Embeddings as Em


def main():
    with open("mail.txt", "w") as fichier:
        fichier.write("\n")
    requete = "timeout"
    date_du_jour = "2026-11-20"
    try:
        with multiprocessing.pool.ThreadPool() as pool:
           requete = pool.apply_async(bp.recuperation_offre_date,args=(date_du_jour,)).get(timeout=60)
            
    except multiprocessing.TimeoutError:
        print("fonction Timeout")

    st.historique_requete(requete,date_du_jour)
    Em.pilotage(26-111851,date_du_jour)
    
if __name__ == "__main__":
    main()

