# # Grafi — la struttura più potente
# Un albero è un caso speciale di grafo. La differenza fondamentale:
# Albero:                    Grafo:
# A → B → D                 A — B
# A → C → E                 |   |
#                           C — D — E
# In un albero ogni nodo ha un solo genitore e non ci sono cicli. In un grafo ogni nodo può connettersi a qualsiasi altro nodo, in qualsiasi direzione, anche formando cicli.
# Esempi reali:

# Google Maps — le città sono nodi, le strade sono connessioni
# Social network — le persone sono nodi, le amicizie sono connessioni
# Reti neurali — i neuroni sono nodi, i pesi sono connessioni
# Internet — i server sono nodi, i cavi sono connessioni

# Come si rappresenta un grafo in Python
# Il modo più comune è la lista di adiacenza — un dizionario dove ogni chiave è un nodo e il valore è la lista dei suoi vicini:
# Mappa delle connessioni tra città pokemon
grafo = {
    "Pallet Town":  ["Viridian City"],
    "Viridian City": ["Pallet Town", "Pewter City", "Viridian Forest"],
    "Viridian Forest": ["Viridian City", "Pewter City"],
    "Pewter City": ["Viridian City", "Viridian Forest", "Cerulean City"],
    "Cerulean City": ["Pewter City", "Vermilion City"],
    "Vermilion City": ["Cerulean City"]
}
# Copia questo nel tuo file — è la mappa di Kanto semplificata. 😄

# Come si attraversa un grafo — BFS e DFS
# Con gli alberi avevi inorder, preorder, postorder. Con i grafi hai due algoritmi fondamentali:
# BFS — Breadth First Search (ricerca in ampiezza)
# Esplora prima tutti i vicini diretti, poi i vicini dei vicini. Usa una queue.
from collections import deque

def bfs(grafo, partenza):
    visitati = set()          # tiene traccia dei nodi già visitati
    coda = deque([partenza])  # inizia dalla città di partenza
    visitati.add(partenza)
    
    while coda:
        citta = coda.popleft()    # prendi il primo nella coda
        print(citta)
        
        for vicino in grafo[citta]:          # guarda i vicini
            if vicino not in visitati:        # se non ancora visitato
                visitati.add(vicino)
                coda.append(vicino)           # aggiungilo alla coda

bfs(grafo, "Pallet Town")

# DFS — Depth First Search (ricerca in profondità)
# Va il più lontano possibile in una direzione prima di tornare indietro. Usa la ricorsione (o uno stack).
def dfs(grafo, nodo, visitati=None):
    if visitati is None:
        visitati = set()
    
    visitati.add(nodo)
    print(nodo)
    
    for vicino in grafo[nodo]:
        if vicino not in visitati:
            dfs(grafo, vicino, visitati)

dfs(grafo, "Pallet Town")
