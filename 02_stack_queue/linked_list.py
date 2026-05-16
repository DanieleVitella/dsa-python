# Linked List — come funziona in memoria
# Prima di scrivere codice, capiamo il problema che risolve.
# Una lista Python è un blocco continuo di memoria — tutti gli elementi sono uno accanto all'altro nella RAM. Questo è ottimo per l'accesso per indice (O(1)), ma ha un problema: se vuoi inserire un elemento in mezzo, devi spostare tutti gli altri.
# Lista Python — inserisci "X" in posizione 2:
# [ a | b | c | d ]  →  [ a | b | X | c | d ]
#                               ↑ tutti si spostano — O(n)
# Una linked list risolve questo — ogni elemento vive dove capita in memoria e conosce solo l'indirizzo del prossimo:
# [ a | •]→[ b | •]→[ X | •]→[ c | •]→[ d | None]
# Inserire "X" significa solo cambiare due indirizzi — O(1).

# Il Nodo — il mattone base
# In una linked list ogni elemento si chiama nodo. Un nodo contiene due cose:
class Nodo:
    def __init__(self, valore):
        self.valore = valore    # il dato
        self.prossimo = None    # riferimento al nodo successivo
# È la prima volta che usi una classe — non preoccuparti della sintassi per ora, la approfondiremo nella fase 2. 
# Per ora pensa a Nodo come a un contenitore con due scomparti: il valore e il puntatore al prossimo.

class LinkedList:
    def __init__(self):
        self.testa = None    # il primo nodo — all'inizio è vuota
    
    def aggiungi(self, valore):
        nuovo_nodo = Nodo(valore)
        
        # Se la lista è vuota, il nuovo nodo diventa la testa
        if self.testa is None:
            self.testa = nuovo_nodo
            return
        
        # Altrimenti scorri fino all'ultimo nodo
        corrente = self.testa
        while corrente.prossimo is not None:
            corrente = corrente.prossimo
        
        # Aggiungi il nuovo nodo alla fine
        corrente.prossimo = nuovo_nodo
    
    def stampa(self):
        corrente = self.testa
        elementi = []
        while corrente is not None:
            elementi.append(str(corrente.valore))
            corrente = corrente.prossimo
        print(" → ".join(elementi))

# Proviamola
lista = LinkedList()
lista.aggiungi("Ciao")
lista.aggiungi("mondo")
lista.aggiungi("!")
lista.stampa()   # Ciao → mondo → !


def cerca(self, valore):
    # Scorre la lista e restituisce True se trova il valore
    for i in lista:
        if i == valore:
            return True
        else:
            False
    # False altrimenti
    pass

def lunghezza(self):
    # Restituisce quanti nodi ci sono nella lista
    lunghezza = len(lista)
    print(lunghezza)
    pass

# Quando funziona:
lista = LinkedList()
lista.aggiungi("Pikachu")
lista.aggiungi("Charmander")
lista.aggiungi("Squirtle")

lista.stampa()                    # Pikachu → Charmander → Squirtle
print(lista.cerca("Charmander"))  # True
print(lista.cerca("Mewtwo"))      # False
print(lista.lunghezza())          # 3