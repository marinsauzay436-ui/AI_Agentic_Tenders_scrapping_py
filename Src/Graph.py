from langgraph.graph import StateGraph, MessagesState, START, END
import BOAMP as bp
import Embeddings as Em
import Date_du_jour as cl
import envoi_email as ee
import tri_reseau_neurone as tr
import MistralIA as Mi
import Suppression as Sp
from typing import TypedDict
import Suppression as Sup

class MonState(TypedDict, total=False):
    date_du_jour:str
    etats_recuperation_offres: str
    tf_idf: list
    embeddings: list
    offres: list
    score: int
    compteur: int
    offre_reste: int


def node_date(state):
    return {"date_du_jour":cl.date_du_jour()}

def node_BOAMP(state):
    etat_offres = bp.recuperation(state["date_du_jour"])
    return{"etats_recuperation_offres":etat_offres}

def node_embeddings(state):
    Tf_idf = Em.pilotage(state["date_du_jour"])
    return{"embeddings":Tf_idf}

def node_offre_oui_non(state):
    if (state["etats_recuperation_offres"] ==  "Pas d'offres aujourd'hui"):
        return "node_envoi_email_non"
    else:
        return "node_embeddings"

def node_envoi_email_non(state):
    ee.envoi_mail_pas_offre()
    return END

def node_tri_reseau(state):
    liste = tr.prediction(state["embeddings"])
    return {"offres":liste,"compteur":0,"offre_reste":len(liste)}

def node_reste_offres(state): 
    if(state["offre_reste"] == 0):
        return "node_envoi_email"
    else:
        state["offre_reste"] = state["offre_reste"] - 1
        return "node_agentIA"

def node_agentIA(state):
    response = Mi.reponse(state["compteur"])
    return {"score":response["score"]}

def node_score(state):
    if(state["score"] < 70):
        return "node_suppression_offre"
    else:
        return "node_liste_envoi"

def node_suppression_offre(state):
    Sup.suppression_offre(state["compteur"])
    return "node_reste_offres"

def node_liste_envoi(state):
    envoi = Mi.reponse_envoi(state["compteur"])
    return {"compteur": state["compteur"] + 1,"offre_rest": state["offre_rest"] - 1}

def node_envoi_email(state):
    ee.envoi_mail_offre()
    return END


graph = StateGraph(MonState)
graph.add_node(node_date)
graph.add_edge(START, "node_date")
graph.add_node(node_BOAMP)
graph.add_edge("node_date", "node_BOAMP")
graph.add_node(node_envoi_email_non)
graph.add_conditional_edges("node_BOAMP",node_offre_oui_non)
graph.add_node(node_embeddings)
graph.add_node(node_tri_reseau)
graph.add_edge("node_embeddings","node_tri_reseau")
graph.add_conditional_edges("node_tri_reseau",node_reste_offres)
graph.add_conditional_edges("node_agentIA",node_score)
graph.add_edge("node_envoi_email",END)
graph.add_conditional_edges("node_suppression_offre",node_reste_offres)
graph.add_conditional_edges("node_liste_envoi",node_reste_offres)

