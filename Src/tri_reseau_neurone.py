import numpy as np
import math as ma
import matplotlib.pyplot as plt
from . import Embeddings as Em
import pandas as pd
from . import fonction_reseau_neurone as fr


def foward(biais,W,nombre_neurone,H,nombre_donnee,position_H,X_entree,position_biais,position_W):
    for h in range(len(nombre_neurone)):
        for i in range(0,nombre_neurone[h]):
            H.append(fr.calcul_etage1(X_entree,W,biais,nombre_donnee,position_W,position_biais))
            position_biais += 1
            position_W += nombre_donnee
        X_entree = H[position_H:position_H+nombre_neurone[h]]
        position_H += nombre_neurone[h]
        nombre_donnee = len(X_entree)
        y_pred = H[-1]
        
    return y_pred

def prediction(liste):
    data = np.load("Data/modele.npz")
    nombre_neurone = data["Nb"]
    W = data["W"]
    biais = data["biais"]
    offres = []
    for j in range(len(liste)):
        ypre = foward(biais, W, nombre_neurone,[], len(liste[j]), 0, liste[j], 0, 0)
        offres.append(ypre)
    np.savez("Data/offres.npz", offres=offres)
    return offres