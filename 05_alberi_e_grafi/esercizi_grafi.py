
grafo = {
    "Pallet Town":  ["Viridian City"],
    "Viridian City": ["Pallet Town", "Pewter City", "Viridian Forest"],
    "Viridian Forest": ["Viridian City", "Pewter City"],
    "Pewter City": ["Viridian City", "Viridian Forest", "Cerulean City"],
    "Cerulean City": ["Pewter City", "Vermilion City"],
    "Vermilion City": ["Cerulean City"]
}
from collections import deque
# ESERCIZIO 1
# Scrivi una funzione esiste_percorso(grafo, partenza, destinazione)
# che restituisce True se esiste un percorso tra due città
# esiste_percorso(grafo, "Pallet Town", "Vermilion City") → True
# esiste_percorso(grafo, "Pallet Town", "Cinnabar Island") → False

def esiste_percorso(grafo, partenza, destinazione):
    visitati = set()
    coda = deque([partenza])
    visitati.add(partenza)

    while coda:
        citta = coda.popleft()
        if citta == destinazione:
            return True
        for vicino in grafo[citta]:
            if vicino not in visitati:
                visitati.add(vicino)
                coda.append(vicino)
            
    return False



print(esiste_percorso(grafo, "Pallet Town", "Vermilion City"))
print(esiste_percorso(grafo, "Pallet Town", "Cinnabar Island"))

# ESERCIZIO 2
# Scrivi una funzione vicini_diretti(grafo, citta)
# che restituisce la lista delle città raggiungibili
# direttamente da una città
# vicini_diretti(grafo, "Viridian City") → ["Pallet Town", "Pewter City", "Viridian Forest"]

def vicini_diretti(grafo, citta):
    return grafo[citta]

print(vicini_diretti(grafo, "Viridian City"))

# Grafo di evoluzione pokemon
# (chi si evolve in chi)
evoluzioni = {
    "Bulbasaur": ["Ivysaur"],
    "Ivysaur": ["Venusaur"],
    "Venusaur": [],
    "Charmander": ["Charmeleon"],
    "Charmeleon": ["Charizard"],
    "Charizard": [],
    "Pichu": ["Pikachu"],
    "Pikachu": ["Raichu"],
    "Raichu": [],
    "Eevee": ["Vaporeon", "Jolteon", "Flareon"],
    "Vaporeon": [],
    "Jolteon": [],
    "Flareon": []
}

# Esercizio 1
#Scrivi una funzione catena_evolutiva(grafo, pokemon) che restituisce tutta la catena evolutiva di un pokemon in ordine.

def catena_evolutiva(grafo, pokemon):
    list = [pokemon]
    while grafo[pokemon]:
        prossimo = grafo[pokemon][0]
        list.append(prossimo)
        pokemon = prossimo
    return list


print(catena_evolutiva(evoluzioni, "Pichu"))
print(catena_evolutiva(evoluzioni, "Eevee"))

# Esercizio 2
# Scrivi una funzione forma_base(grafo, pokemon) che dato qualsiasi pokemon della catena, risale alla forma base.
def forma_base(grafo, pokemon):
    for pkmn, lista in grafo.items():
        if pokemon in lista:
            return forma_base(grafo, pkmn)
    return pokemon
        

print(forma_base(evoluzioni, "Charizard"))   # → "Charmander"
print(forma_base(evoluzioni, "Pikachu")  )   # → "Pichu"
print(forma_base(evoluzioni, "Bulbasaur") )  # → "Bulbasaur"