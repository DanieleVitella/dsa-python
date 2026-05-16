# Il dizionario è una hash map, invece di accedere agli elementi per 
# posizione numerica, accedi per chiave.

user = {
    "nome": "Daniele",
    "età": 28,
    "ruolo": "developer"
}

# accesso per chiave - O(1), istantaneo come l'indice
print(user["nome"]) # Daniele
print(user["ruolo"]) # developer

# Perchè è O(1)? Python prende il nome, ci applica una funzione matematica
# chiamata hash, ottiene la posizione in memoria. Non cerca - calcola

# user.values() ottieni i valori nel dizionario