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
        
    return H, y_pred, X_entree,biais,W
    

def backward(gradient_h, calcul_dL_value, W, X, H,
             learning_rate, gradient_biais, biais,
             nombre_neurone):

    # 1. Calcul des deltas
    delta = fr.delta(nombre_neurone,H,W,calcul_dL_value)

    position_W = 0
    position_H = 0
    X_entree = X

    # 2. Calcul des gradients
    for t in range(len(nombre_neurone)):

        for j in range(nombre_neurone[t]):

            indice_H = position_H + j

            # Gradient du biais
            gradient_biais[indice_H] = delta[indice_H]

            # Gradients des poids
            for i in range(len(X_entree)):

                gradient_h[position_W] = X_entree[i] * delta[indice_H]

                position_W += 1

        X_entree = H[position_H:position_H+nombre_neurone[t]]
        position_H += nombre_neurone[t]

    # 3. Mise à jour des poids
    for i in range(len(W)):
        W[i] = fr.descente_gradiant(
            W[i], learning_rate, gradient_h[i]
        )

    # 4. Mise à jour des biais
    for i in range(len(biais)):
        biais[i] = fr.descente_gradiant(
            biais[i], learning_rate, gradient_biais[i]
        )

    return gradient_h, W, gradient_biais, biais


def main_neurone():

    # Paramètres
    nombre_etage = 2
    epoch = 10000
    learning_rate = 0.1

    # Données de test
    X,Y,nombre_donnee = fr.recuperation_donnee()

    tab_mse = []
    nombre_neurone = []

    # Initialisation
    W, neurone_nb, nombre_neurone = fr.init_W(
        nombre_donnee, nombre_etage, nombre_neurone
    )

    biais = fr.init_biais(neurone_nb)

    gradient_h = np.zeros(len(W))
    gradient_biais = np.zeros(len(biais))

    # Entraînement
    for j in range(epoch):
        for t in range(len(X)):
            # Forward
            H, ypre, _, _, _ = foward(biais, W, nombre_neurone,[], len(X[t]), 0, X[t], 0, 0)

            # Calcul de la loss
            MSE_value = (ypre-Y[t])**2

            # Dérivée de la loss
            calcul_dL_value = fr.calcul_dL(ypre, Y[t], nombre_donnee)

            # Backward
            gradient_h, W, gradient_biais, biais = backward(gradient_h, calcul_dL_value,W, X[t], H, learning_rate,gradient_biais, biais, nombre_neurone)
            tab_mse.append(MSE_value)

    # Prédiction finale
    H, ypre, _, _, _ = foward(
        biais, W, nombre_neurone,
        [], nombre_donnee, 0, X, 0, 0
    )

    print("Architecture :", nombre_neurone)
    print("Prédiction finale :", ypre)
    print("Valeur attendue :", Y)

    plt.figure()
    plt.plot(tab_mse)
    plt.ylabel("MSE")
    plt.xlabel("Epoch")
    plt.title("Evolution de la fonction de coût")
    plt.grid()
    np.savez("Data/modele.npz", W=W, biais=biais,Nb=nombre_neurone)
    plt.show()

    return W, biais,nombre_neurone


main_neurone()
