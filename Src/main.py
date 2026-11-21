from . import BOAMP as bp
from . import Calcul_Date as cd
from . import stockage as st
from datetime import date
import concurrent.futures
 


def main():
    
    date_du_jour = "2026-11-20"
    with concurrent.futures.ThreadPoolExecutor() as executor:
        requete = executor.submit(bp.recuperation_offre_date(date_du_jour))
        try:
            result = requete.result(timeout=30)
        except TimeoutError:
            print("fonction Timeout")

    st.historique_requete(requete,date_du_jour)

if __name__ == "__main__":
    main()

