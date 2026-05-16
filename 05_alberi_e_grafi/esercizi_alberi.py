class Nodo:
    def __init__(self, valore):
        self.valore = valore
        self.sinistro = None
        self.destro = None

radice = Nodo("Eevee")
radice.sinistro = Nodo("Pikachu")
radice.destro = Nodo("Charmander")
radice.sinistro.sinistro = Nodo("Bulbasaur")
radice.sinistro.destro = Nodo("Squirtle")
radice.destro.destro = Nodo("Jigglypuff")

# Costruiamo questo albero:
#
#           Eevee
#          /     \
#      Pikachu  Charmander
#      /    \        \
# Bulbasaur Squirtle  Jigglypuff

# ESERCIZIO 1
# Scrivi una funzione conta_nodi(nodo)
# che conta quanti nodi ha l'albero
# conta_nodi(radice) → 6

def conta_nodi(nodo):
    if nodo is None:
        return 0
    else:
        return 1 + conta_nodi(nodo.sinistro)+ conta_nodi(nodo.destro)

#print(conta_nodi(radice))


# ESERCIZIO 2
# Scrivi una funzione altezza(nodo)
# che restituisce l'altezza dell'albero
# (numero di livelli)
# altezza(radice) → 3

def altezza(nodo):
    if nodo is None:
        return 0
    else:
        return 1 + max(altezza(nodo.sinistro), altezza(nodo.destro))
    
#print(altezza(radice))

# ESERCIZIO 3
# Scrivi una funzione cerca_pokemon(nodo, nome)
# che restituisce True se il pokemon esiste nell'albero
# cerca_pokemon(radice, "Squirtle") → True
# cerca_pokemon(radice, "Mewtwo") → False

def cerca_pokemon(nodo, nome):
    if nodo is None:
        return False
    if nodo.valore == nome:
        return True
    else:
        return cerca_pokemon(nodo.sinistro, nome) or cerca_pokemon(nodo.destro, nome)

print(cerca_pokemon(radice, "Pikachu"))
print(cerca_pokemon(radice, "Diglett"))
print(cerca_pokemon(radice, "Ash"))