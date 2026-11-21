from . import BOAMP as bp
from . import Calcul_Date as cd
from . import stockage as st
from datetime import date

def main():
    
    date_du_jour = "2026-11-20"
    requete = bp.recuperation_offre_date(date_du_jour)
    st.historique_requete(requete,date_du_jour)

if __name__ == "__main__":
    main()