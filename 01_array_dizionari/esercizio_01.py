# Hai questa lista di prodotti

prodotti = [
    {"id": 1, "nome": "laptop", "prezzo":999},
    {"id": 2, "nome": "mouse", "prezzo":29},
    {"id": 3, "nome": "tastiera", "prezzo":79},
    {"id": 4, "nome": "monitor", "prezzo":399},
    {"id": 5, "nome": "cuffie", "prezzo":149},
]

# ESERCIZIO 1
# Scrivi una funzione che cerca un prodotto per nome nella lista
# Quanto è O(?) questa funzione?

# Risposta: O(n)
lista = ["laptop", "mouse", "tastiera", "monitor", "cuffie"]
def cerca(lista, name):
    for i in lista:
        if i == name:
            return True
            
    else:
        return False
        
# ESERCIZIO 2
# Converti la lista in un dizionario con l'id come chiave
# Poi scrivi una funzione che trova un prodotto per id
# Quanto è O(?) questa nuova versione?
# Risposta: O(1)

prodotti_dict = {}
for prodotto in prodotti:
    prodotti_dict[prodotto["id"]] = prodotto
    
print(prodotti_dict)


def trova_per_id(dict, product_id):
    risultato = dict[product_id]
    return risultato



# ESERCIZIO 3
# Trova tutti i prodotti con prezzo sotto i 100euro
# Salvali in una nuova lista

nuova_lista = []


for x in prodotti_dict.values():
    if x['prezzo'] < 100:
        nuova_lista.append(x)
    
print(nuova_lista)