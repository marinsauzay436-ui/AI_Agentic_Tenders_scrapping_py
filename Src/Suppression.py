from datetime import date, datetime
aujourdhui = date.today()
print(aujourdhui)
date_str = "2026-11-25"
date_tab = list(date_str)
parsed_dt1 = datetime.today()
dt2 = datetime(int(date_tab[0]+date_tab[1]+date_tab[2]+date_tab[3]),int(date_tab[5]+date_tab[6]),int(date_tab[8]+date_tab[9]),00,00,00) 
print(dt2-parsed_dt1)

def Suppression():
    return