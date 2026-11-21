from Src import BOAMP as bp

def test_BOAMP():
    date_du_jour = "2026-11-20"
    assert bp.recuperation_offre_date(date_du_jour) == "Bonne execution"

def test_gestion_erreur():
    assert bp.gestion_erreur(200) == "Ok"