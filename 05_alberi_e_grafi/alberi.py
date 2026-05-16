# Vocabolario base
#           Radice (root)
#              [A]
#             /   \
#           [B]   [C]        ← figli di A
#           / \     \
#         [D] [E]   [F]      ← foglie
# TermineSignificato
# Radice: Ilnodo in cima — senza genitore
# Figlio: Nodo che dipende da un altro
# Genitore: Nodo che ha figli
# Foglia: Nodo senza figli
# Altezza: Numero di livelli dell'albero

class Nodo:
    def __init__(self, valore):
        self.valore = valore
        self.sinistro = None
        self.destro = None

# Costruiamo questo albero:
#
#           Eevee
#          /     \
#      Pikachu  Charmander
#      /    \        \
# Bulbasaur Squirtle  Jigglypuff

radice = Nodo("Eevee")
radice.sinistro = Nodo("Pikachu")
radice.destro = Nodo("Charmander")
radice.sinistro.sinistro = Nodo("Bulbasaur")
radice.sinistro.destro = Nodo("Squirtle")
radice.destro.destro = Nodo("Jigglypuff")

#1. In-order — Sinistro → Radice → Destro
def inorder(nodo):
    if nodo is None:
        return
    inorder(nodo.sinistro)    # vai a sinistra
    print(nodo.valore)         # stampa
    inorder(nodo.destro)       # vai a destra

inorder(radice)
# Bulbasaur → Pikachu → Squirtle → Eevee → Charmander → Jigglypuff

#2. Pre-order — Radice → Sinistro → Destro
def preorder(nodo):
    if nodo is None:
        return
    print(nodo.valore)          # stampa prima
    preorder(nodo.sinistro)     # poi sinistra
    preorder(nodo.destro)       # poi destra

preorder(radice)
# Eevee → Pikachu → Bulbasaur → Squirtle → Charmander → Jigglypuff

#3. Post-order — Sinistro → Destro → Radice
def postorder(nodo):
    if nodo is None:
        return
    postorder(nodo.sinistro)
    postorder(nodo.destro)
    print(nodo.valore)          # stampa per ultimo

postorder(radice)
# Bulbasaur → Squirtle → Pikachu → Jigglypuff → Charmander → Eevee