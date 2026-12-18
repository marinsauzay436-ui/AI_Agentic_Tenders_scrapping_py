from datetime import date, datetime

def date_du_jour():
    
    aujourdhui = date.today()
    return aujourdhui


def date_calcul(dt2,aujourdhui):

    aujourdhui = date.today()
    date_tab = list(dt2)
    dt2conv = datetime(int(date_tab[0]+date_tab[1]+date_tab[2]+date_tab[3]),int(date_tab[5]+date_tab[6]),int(date_tab[8]+date_tab[9]),00,00,00) 
    print(aujourdhui)
    dt1_auj = datetime.today()
    diff = dt2conv-dt1_auj
    print(diff)
    return diff

