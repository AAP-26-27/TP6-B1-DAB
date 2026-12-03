#! /usr/bin/env python3

"""
Implémentation du tri fusion de listes pythons et de listes chaînées
"""

import random
import math
import sys
import time
from TAD.listes_simplement_chainees import *
from igdb import *
from my_plot import *

nb_comparaisons = 0
nb_affectations = 0
nb_comparaisons_listes = 0
nb_affectations_listes = 0

def init_list_aleatoire(taille) : 
    """initialise une liste de taille entiers aléatoirement """
    L = []
    for i in range(taille):
        L.append(random.randint(1,taille))
    return L

def comparer_generique(e1,e2,cle=None): 
    """ Renvoie une valeur positive si e1>=e2
    On peut se contenter de renvoyer e1-e2 : en effet si e1>=e2; e1-e2>=0
    NB : attention à la nature du champ ! 
    On peut comparer des chaines avec les opérateurs habituels, 
    mais on ne peut pas en faire la soustraction... 
    Si cle est None, on compare directement les elements """

    # TODO: rien à faire

    if cle is None : 
        return e1-e2
    else : 
        return e1[cle]-e2[cle]


def comparer_ids(e1,e2) :
    """ Comparer deux jeux à partir de leur champ id_jeu """
    return comparer_generique(e1, e2, "id_jeu")

def comparer_annees(e1,e2) : 
    """ Comparer deux jeux à partir de leur champ annee """
    return comparer_generique(e1, e2, "annee")

def comparer_mois(e1,e2) : 
    """ Comparer deux jeux à partir de leur champ mois """
    return comparer_generique(e1, e2, "mois")

def comparer_noms(e1,e2) : 
    """ Comparer deux jeux à partir de leur champ nom_jeu (sans tenir compte de la casse) """
    nom1 = e1["nom_jeu"].lower()
    nom2 = e2["nom_jeu"].lower()
    # On ne peut pas soustraire des chaînes : (True - False) donne 1, 0 ou -1
    return (nom1 > nom2) - (nom1 < nom2)

################# TRI FUSION DE LISTES PYTHON ################# 

def est_triee(L,fn_comparaison):
    """ Renvoie True si L (liste python) est triée par ordre croissant du point de vue de la fonction de comparaison utilisée """
    for i in range(len(L) - 1):
        if fn_comparaison(L[i], L[i+1]) > 0:
            return False
    return True
        
def tri_fusion(T, debut, fin,fn_comparaison): 
    # TODO : rien à faire

    if (debut < fin) :
        milieu = (debut + fin)//2
        tri_fusion(T, debut, milieu,fn_comparaison)
        tri_fusion(T, milieu + 1, fin,fn_comparaison)
        fusionner(T, debut, milieu, fin,fn_comparaison)

def fusionner(T, d, m, f,fn_comparaison):
    # Une comparaison = un appel à fn_comparaison
    # Une affectation = une écriture d'un élément dans T

    global nb_affectations
    global nb_comparaisons

    aux = T[d:f+1].copy() 				    # Copie des éléments à fusionner
    i = 0
    j = m - d + 1
    k = 0
    while i <= m - d and j <= f - d: 		# Fusion des deux parties triées
        nb_comparaisons += 1
        if  fn_comparaison(aux[i],aux[j]) <= 0:		
            T[d + k] = aux[i]; i += 1		# aux[i] est plus petit : on le place dans t
        else:
            T[d + k] = aux[j] ; j += 1		# aux[j] est plus petit : on le place dans t
        k += 1
        nb_affectations += 1

    while i <= m - d:					    # Recopie des éléments restants de la partie gauche
        T[d+k] = aux[i]; i += 1; k += 1
        nb_affectations += 1

    while j <= f - d:					    # Recopie des éléments restants de la partie droite
        T[d+k] = aux[j]; j += 1; k += 1
        nb_affectations += 1

################# TRI FUSION DE LISTES CHAINEES ################# 

def liste_est_triee(L,fn_comparaison):
    """ Renvoie True si L (liste chainee) est triée par ordre croissant 
    du point de vue de la fonction de comparaison utilisée """
    cell = L.tete
    while cell is not None and cell.suivant is not None:
        if fn_comparaison(cell.valeur, cell.suivant.valeur) > 0:
            return False
        cell = cell.suivant
    return True

def creer_liste_chainee(L, nom, fn_legende, fn_data) :
    """ Insère les éléments d'une liste python dans une liste chainée, en gardant le même ordre. 
    On insère donc en tête dans la liste chainee en commençant par la fin de la liste python """

    # TODO: rien à faire

    LC = ListeChainee(nom, fn_legende, fn_data)
    for e in range(len(L)-1,-1,-1): 
        LC.inserer_tete(L[e])
    return LC

def milieu(cell) : 
    """ Renvoie un pointeur vers le milieu de la liste chainée """
    global nb_affectations_listes
    lent = cell
    if lent.suivant is not None :
        rapide = lent.suivant
        # nb_affectations_listes += 1

    while rapide is not None and rapide.suivant is not None: 
        # nb_affectations_listes += 2
        lent = lent.suivant
        rapide = rapide.suivant.suivant

    return lent

def tri_fusion_liste_chainee(tete,fn_comparaison,fn_fusion=None): 
    """ Tri fusion de listes chainees. Ici, il ne faut plus échanger mais chainer """

    # fn_fusion : fonction de fusion à utiliser (itérative par défaut)

    if fn_fusion is None:
        fn_fusion = fusionner_listes_chainees

    global nb_affectations_listes
    global nb_comparaisons_listes

    if tete is not None and tete.suivant is not None: 
        # Au moins deux cellules : on peut trouver un milieu
        m = milieu(tete)

        # On coupe en deux à partir du milieu
        droite = m.suivant
        m.suivant = None 
        nb_affectations_listes += 1 

        # On trie récursivement chaque liste 
        gauche = tri_fusion_liste_chainee(tete,fn_comparaison,fn_fusion)
        droite = tri_fusion_liste_chainee(droite,fn_comparaison,fn_fusion)
        return fn_fusion(gauche,droite,fn_comparaison)
    else : 
        return tete

def fusionner_listes_chainees_rec(cell1,cell2,fn_comparaison):
    """ Fusionner deux listes triées pour produire une liste globalement triée
    De manière récursive ! """

    global nb_comparaisons_listes
    global nb_affectations_listes

    # Ordre de récurrence : le nombre total de cellules des deux listes
    # Cas de base : une des deux listes est vide, on renvoie l'autre
    if cell1 is None:
        return cell2
    if cell2 is None:
        return cell1

    # Cas général : la plus petite tête passe devant,
    # puis on la chaîne à la fusion de tout ce qui reste
    nb_comparaisons_listes += 1
    nb_affectations_listes += 1
    if fn_comparaison(cell1.valeur, cell2.valeur) <= 0:   # <= : tri stable
        cell1.suivant = fusionner_listes_chainees_rec(cell1.suivant, cell2, fn_comparaison)
        return cell1
    else:
        cell2.suivant = fusionner_listes_chainees_rec(cell1, cell2.suivant, fn_comparaison)
        return cell2


def fusionner_listes_chainees(cell1, cell2,fn_comparaison):
    """ Fusionner deux listes chaînées triées pour produire une liste globalement triée
    De manière itérative ! """

    global nb_comparaisons_listes
    global nb_affectations_listes

    # Cellule fictive placée avant la tête : évite de traiter le premier élément à part
    fictive = Cellule(None)
    queue = fictive

    while cell1 is not None and cell2 is not None:
        nb_comparaisons_listes += 1
        if fn_comparaison(cell1.valeur, cell2.valeur) <= 0:   # <= : tri stable
            queue.suivant = cell1
            cell1 = cell1.suivant
        else:
            queue.suivant = cell2
            cell2 = cell2.suivant
        queue = queue.suivant
        nb_affectations_listes += 1

    # On accroche d'un seul coup ce qui reste
    queue.suivant = cell1 if cell1 is not None else cell2
    nb_affectations_listes += 1

    return fictive.suivant


################# BENCHMARK ################# 

def benchmark(L, nom_liste, taille_max,nombre_pas=20, fn_comparaison=None, suffixe=""): 
    """Mesure les performances des trois tris fusion sur les données de la liste python L :
    liste python, liste chaînée avec fusion itérative, liste chaînée avec fusion récursive """
    
    global nb_affectations
    global nb_comparaisons
    global nb_affectations_listes
    global nb_comparaisons_listes

    if len(L) < taille_max : 
        sys.stderr.write("La liste fournie est trop petite !\n")
        return 

    if fn_comparaison is None: 
        fn_comparaison = comparer_generique

    # La fusion récursive empile un appel par élément fusionné
    sys.setrecursionlimit(max(sys.getrecursionlimit(), taille_max + 1000))

    pas = max(1,taille_max//nombre_pas)
    tailles = list(range(pas, taille_max+1, pas))
    res = {cle: [] for cle in ("comp", "aff", "duree", "comp_it", "aff_it", "duree_it",
                               "comp_rec", "aff_rec", "duree_rec")}

    for n in tailles:
        # 1) liste python
        L1 = L[:n]
        nb_comparaisons = nb_affectations = 0
        debut = time.perf_counter()
        tri_fusion(L1, 0, n-1, fn_comparaison)
        res["duree"].append(1000 * (time.perf_counter() - debut))
        res["comp"].append(nb_comparaisons)
        res["aff"].append(nb_affectations)

        # 2) et 3) listes chaînées
        for nom, fn_fusion in (("it", fusionner_listes_chainees), ("rec", fusionner_listes_chainees_rec)):
            L2 = creer_liste_chainee(L[:n], nom_liste, afficher_legende_tabulaire, afficher_data_tabulaire)
            nb_comparaisons_listes = nb_affectations_listes = 0
            debut = time.perf_counter()
            L2.tete = tri_fusion_liste_chainee(L2.tete, fn_comparaison, fn_fusion)
            res["duree_" + nom].append(1000 * (time.perf_counter() - debut))
            res["comp_" + nom].append(nb_comparaisons_listes)
            res["aff_" + nom].append(nb_affectations_listes)

    reference = [n * math.log2(n) for n in tailles]

    add_plot(tailles, res["comp"], "Liste python : comparaisons", "*")
    add_plot(tailles, res["aff"], "Liste python : affectations", "o")
    add_plot(tailles, res["comp_it"], "Liste chaînée : comparaisons", "+")
    add_plot(tailles, res["aff_it"], "Liste chaînée (itérative) : affectations", "x")
    add_plot(tailles, res["aff_rec"], "Liste chaînée (récursive) : affectations", ".")
    add_plot(tailles, reference, "n x log2(n)", "")
    write_plot(f"fusion{suffixe}.png", "taille de la liste à trier", "nombre d'opérations", "Opérations : " + nom_liste)

    add_plot(tailles, res["duree"], "Liste python", "*")
    add_plot(tailles, res["duree_it"], "Liste chaînée, fusion itérative", "+")
    add_plot(tailles, res["duree_rec"], "Liste chaînée, fusion récursive", "x")
    write_plot(f"durees_fusion{suffixe}.png", "taille de la liste à trier", "durée (ms)", "Durées : " + nom_liste)

    res["n"] = tailles
    return res


def verifier_stabilite(L):
    """ L est supposée triée par id_jeu. Après un tri par année, les jeux d'une même année
    doivent être restés rangés par id_jeu croissant """
    copie = L.copy()
    tri_fusion(copie, 0, len(copie)-1, comparer_annees)
    return all(a["annee"] < b["annee"] or a["id_jeu"] < b["id_jeu"]
               for a, b in zip(copie, copie[1:]))


if __name__ == "__main__":
    random.seed(1)   # mêmes listes aléatoires à chaque exécution

    # Partie 1 : tri fusion de listes d'entiers python  #################
    taille = 10000
    L = init_list_aleatoire(taille)
    original = L.copy()
    print("est trié ?", est_triee(L,comparer_generique))

    nb_affectations = 0
    nb_comparaisons = 0
    tri_fusion(L, 0, len(L)-1,comparer_generique)

    print("Affectations :", nb_affectations, "comparaisons : ", nb_comparaisons)
    print("est trié ?", est_triee(L,comparer_generique))
    print("identique à sorted() ?", L == sorted(original))

    nb_comparaisons = nb_affectations = 0
    tri_fusion(L, 0, len(L)-1,comparer_generique)
    print("Liste déjà triée -> affectations :", nb_affectations, "comparaisons :", nb_comparaisons)

    # on mesure sur la liste non triée
    benchmark(original, "liste d'entiers", taille, 20, suffixe="_entiers")

    # Partie 2 : tests sur des listes python de jeux #################
    jeux = extraire_donnees("IGDB/jeux_consoles.csv")
    for nom, fn in (("id", comparer_ids), ("nom", comparer_noms), ("annee", comparer_annees), ("mois", comparer_mois)):
        print(f"Liste initiale triée par {nom} ?", est_triee(jeux, fn))
    print("Tri stable ?", verifier_stabilite(jeux))
    benchmark(jeux, "jeux console, tri par nom", 40000, 20, comparer_noms, suffixe="_jeux")

    # Partie 3 : tri fusion de listes chainees #################
    LC = creer_liste_chainee(jeux, "Jeux console", afficher_legende_tabulaire, afficher_data_tabulaire)
    LC.tete = tri_fusion_liste_chainee(LC.tete, comparer_mois)
    print("Liste chaînée triée par mois ?", liste_est_triee(LC, comparer_mois))
    LC.tete = tri_fusion_liste_chainee(LC.tete, comparer_annees)
    print("Liste chaînée triée par annee ?", liste_est_triee(LC, comparer_annees))
    print("Longueur conservée ?", LC.longueur() == len(jeux))

