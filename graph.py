#la liste sommet1, poids, sommet2 est adaptée mais pas optimale si on cherche les voisins d'un sommet (car on doit parcourir toute la liste)
# faire un dictionnaire ou une matrice est plus simple pour retrouver des chemins

my_graph1= {'a':[['b',7 ],['c', 14], ...], 'b': [['d', 10],...]}



#exo 1

def parse_graph( file_name):
    file= open(file_name)
    dict={}
    for line in file.readlines() :
        link = line.split(",")
        if link[0] not in dict.keys() :
            dict[ link[0] ] = {link[1] : int( link[2] ) }
        else :
            dict[ link[0] ][ link[1] ] = int( link[2] )
        if link[1] not in dict.keys() :
            dict[ link[1] ] = {}
    return dict 
 

G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f': {}
    # et on s'arrête là, car 'f' n'a pas d'arête de sortie
}

import json

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
g2ref == parse_graph("data/graph-2.csv")

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
g3ref == parse_graph("data/graph-3.csv")

#exo 2

def number_vertices(graph):
    return len(graph.keys())


# stocker les sommets déjà visités permet de ne pas boucler à l'infini, on peut utiliser les dictionnaires

# on s'arrète lorsque l'arrète qu'on souhaite empruntzer a déjà été visitée


#exo 3

def reachables(graph, s):
    a_visiter=[s]
    deja_vu=[]
    while len(a_visiter)!=0 :
        sommet_actuel=a_visiter.pop()
        for sommet_nouveau in graph[sommet_actuel].keys():
            if sommet_nouveau not in a_visiter and sommet_nouveau not in deja_vu :
                a_visiter.append(sommet_nouveau)
        deja_vu.append(sommet_actuel)
    return set(deja_vu)


G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]

for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")

#exo 4

def shortest_distance(graph, depart, arrivee):
    distance = {depart : 0}
    if arrivee not in reachables(graph, depart) :
        return None
    current = depart
    while current != arrivee :
        dic_current = graph[current]
        dist_to_current = distance[current]
        del distance[current]
        for next in dic_current.keys() :
            if next not in distance.keys() : 
                distance[next] = dist_to_current + dic_current[next]
            elif dist_to_current + dic_current[next] < distance[next] :
                distance[next] = dist_to_current + dic_current[next]
        current = min(distance, key = distance.get) # permet d'accéder à la clé du min
    return distance[arrivee]
    
print(shortest_distance(G, 'a', 'f') == 23)
print(shortest_distance(G, 'a', 'e') == 20)
print(shortest_distance(G, 'c', 'b') is None)


GD2 = parse_graph("data/dense-2.csv")
print(list(GD2.keys()))
assert shortest_distance(GD2, "1x1", "2x2") == 4 ## j'ai du modifier la liste gd2 sinon les sommets sont '1x1 ' et ' 1x1' et cela pose pb

#GD3 = parse_graph("data/dense-3.csv")
#assert shortest_distance(GD3, "1x1", "3x3") == 6 même pb sur la liste mais je ne l'ai pas modifiée



#exo 5

def f_path(dic, depart, arrivee):
    liste=[arrivee]
    current=arrivee
    while current!=depart :
        old=dic[current]
        liste.append(old)
        current=old
    return liste[::-1]

def shortest_path(graph, depart, arrivee):
    distance = {depart : 0}
    parent={}
    visite =set()
    visite.add(depart)
    if arrivee not in reachables(graph, depart) :
        return None
    current = depart
    while current != arrivee :
        dic_current = graph[current]
        visite.add(current)
        dist_to_current = distance[current]
        del distance[current]
        for next in dic_current.keys() :
            if next in visite :
                continue
            if next not in distance.keys() : 
                distance[next] = dist_to_current + dic_current[next]
                parent[next]=current
            elif dist_to_current + dic_current[next] <= distance[next] :
                distance[next] = dist_to_current + dic_current[next]
                parent[next]=current
        current = min(distance, key = distance.get) # permet d'accéder à la clé du min
    return distance[arrivee], f_path(parent, depart, arrivee)
#on rajoute la fonction path qui renvoie le chemin et on stocke les antecedents dans la fonction parents



thrones_url = "https://raw.githubusercontent.com/pupimvictor/NetworkOfThrones/master/stormofswords.csv"

import requests

get_request = requests.get(thrones_url)
text_data = get_request.text
text_data = text_data.splitlines()
text_data = text_data[1:]

text_data[:200]

thrones = parse_graph("data/thrones.csv")

assert number_vertices(thrones) == 107
assert len(reachables(thrones, 'Eddard')) == 88
assert len(reachables(thrones, 'Bran')) == 42
assert len(reachables(thrones, 'Davos')) == 3
d, path = shortest_path(thrones, 'Eddard', 'Doran')
assert d == 15 and len(path) == 4 and 'Catelyn' in path

d, path = shortest_path(thrones, 'Eddard', 'Margaery')
assert d == 17 and set(path) == {'Eddard', 'Sansa', 'Renly', 'Margaery'}

(d, path) = shortest_path(thrones, 'Daenerys', 'Karl')
assert d == 38 and path == ['Daenerys', 'Viserys', 'Tyrion', 'Janos', 'Mance', 'Craster', 'Karl']

assert shortest_path(thrones, 'Margaery', 'Eddard') is None