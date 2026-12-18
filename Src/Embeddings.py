import os, os.path
from . import BOAMP as bp
import json
from collections import Counter
import numpy as np
import pandas as pd

#je récupere chaque offre et je la stock dans une liste
def Recuperation_dossier(date_du_jour):
    contenu = []
    liste_dossier = os.listdir("Data/Offres_BOAMP/+f{date_du_jour}")
    print(liste_dossier)
    for i in liste_dossier:
        data = "Data/Offres_BOAMP/2026-11-20/" + i
        with open(data, "r") as fichier:
            contenu.append(json.load(fichier))
    return contenu

#j'enleve la ponctuation de chaque offre
def Remove_ponctuation(offres): #une offre
    objet = []
    ponctuations = "?.;/:!()'"
    for i in range(len(offres)):
        objet.append(offres[i]["objet"])
        for ponctuation in ponctuations:
            objet[i] = objet[i].replace(ponctuation,"")
    return objet



def tokenize(offre): #une offre
    return offre.lower().split(" ")


def build_corpus(offres):
    words_set = set()
    for offre in offres:
        for word in tokenize(offre):
            words_set.add(word)
        res = {}
    for i, word in enumerate(list(words_set)):
        res[word] = i
    return res


def get_tf(offres, corpus):
    res = []
    for offre in offres:
        freq = [0]*len(corpus)
        for word in tokenize(offre):
            freq[corpus[word]] += 1
        total_compt = sum(freq)
        for i in range(len(freq)):
            freq[i] /= total_compt
        res.append(freq)
    return res


def count(offres):
    res = []
    for offre in offres:
        res += tokenize(offre)
    return Counter(res)


def get_idf(offres, corpus):
    n_offres = len(offres)
    compter = count(offres)
    res = [0]*len(corpus)
    for word, i in corpus.items():
        res[i] = 1 + np.log((n_offres+1)/(1+ compter[word]))
    return res


def normalize(vector):
    norm_constant = np.sqrt(sum(num**2 for num in vector))
    for i in range(len(vector)):
        vector[i] /= norm_constant
    return vector


def get_tfidf(offres,corpus):
    tf = get_tf(offres,corpus)
    idf = get_idf(offres,corpus)
    for i,offre in enumerate(tf):
        for j in range(len(offre)):
            offre[j] *= idf[j]
        tf[i] = normalize(offre)
    return tf

def pilotage(date_du_jour):
    corpus = Recuperation_dossier(date_du_jour)
    corpus_sans_ponctuation = Remove_ponctuation(corpus)
    corpus_token = build_corpus(corpus_sans_ponctuation)
    print(corpus_token)
    Tfidf = get_tfidf(corpus_sans_ponctuation,corpus_token)
    DF = pd.DataFrame(Tfidf)
    DF.to_csv("Data/Matrice_embeddinds/x_train.csv")
    print(f"\n{Tfidf}")
    
    return Tfidf
    
