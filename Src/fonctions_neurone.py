import numpy as np
import math as ma
import matplotlib.pyplot as plt
from . import Embeddings as Em
import pandas as pd


def sigmoid(X):
    return 1/(1+ma.exp(-X))

def derisigmoid(X):
    return ma.exp(-X)/(1+ma.exp(-X))**2

def MSE(y_pred,y_vrai,n):
    mse_value = 0
    for i in range(0,n):
        mse_value += (y_vrai[i]-y_pred[i])**2
    return mse_value/n

def calcul_etage1(X,W,biais,nombre_donnee,position_W,position_biais):
    eq = 0
    for i in range(nombre_donnee):
        eq += X[i]*W[i+position_W]
    result = sigmoid(eq+biais[position_biais])
    return result

def calcul_dL(y_pred,y_vrai,nombre_donnee):
    som = 2*(y_pred-y_vrai)
    return som

def neurone(W,X,biais,nombre_donnee,position):
    eq = 0
    for i in range(0,nombre_donnee):
        eq += X[i]*W[i]
    result = sigmoid(eq+biais[position])
    return result


def descente_gradiant(W,learning_rate,calcul_dl_value):
    w_new = W - learning_rate*calcul_dl_value
    return w_new

def recuperation_donnee():

    Y = Em.donneverification
    X = Em.pilotage
    n = len(X)

    return X,Y,n

def delta(nombre_neurone, H, W, calcul_dL_value):

    delta = np.zeros(len(H))

    # Calcul du delta de sortie
    delta[-1] = calcul_dL_value * H[-1] * (1-H[-1])

    position_W = len(W)

    # Parcours des couches à l'envers
    for k in range(len(nombre_neurone)-2, -1, -1):

        debut = sum(nombre_neurone[:k])
        fin = debut + nombre_neurone[k]

        # Position des poids reliant les deux couches
        position_W -= nombre_neurone[k] * nombre_neurone[k+1]

        # Parcours des neurones de la couche actuelle
        for j in range(debut, fin):

            somme = 0

            # Parcours des neurones de la couche suivante
            for l in range(nombre_neurone[k+1]):

                indice_W = position_W + l*nombre_neurone[k] + (j-debut)

                somme += W[indice_W] * delta[fin+l]

            delta[j] = H[j] * (1-H[j]) * somme

    return delta


def init_W(nombre_donnee,nombre_etage,nombre_neurone):
    W = []
    taille = nombre_donnee**2
    nombre_neurone_t0 = nombre_donnee
    nombre_neurone_t1 = nombre_donnee//2
    nombre_neurone.append(nombre_neurone_t0)
    neurone_nb = nombre_neurone_t0
    for i in range(1,nombre_etage):
        neurone_nb += nombre_neurone_t1
        taille += nombre_neurone_t0*nombre_neurone_t1
        nombre_neurone_t0 = nombre_neurone_t1
        nombre_neurone_t1 = max(1, nombre_neurone_t1 // 2)
        
        nombre_neurone.append(nombre_neurone_t0)

    taille += nombre_neurone_t0
    neurone_nb += 1
    nombre_neurone.append(1)
    for i in range(0,taille):
        W.append(np.random.uniform(-1,1))
    return W,neurone_nb,nombre_neurone

def init_biais(nombre_donnee):
    Biais = []
    for i in range(0,nombre_donnee):
        Biais.append(0)
    return Biais