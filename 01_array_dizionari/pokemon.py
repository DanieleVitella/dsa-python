pokemon = [
    {"id": 1, "nome": "Bulbasaur", "tipo": "erba", "hp": 45, "attacco": 49},
    {"id": 4, "nome": "Charmander", "tipo": "fuoco", "hp": 39, "attacco": 52},
    {"id": 7, "nome": "Squirtle", "tipo": "acqua", "hp": 44, "attacco": 48},
    {"id": 25, "nome": "Pikachu", "tipo": "elettro", "hp": 35, "attacco": 55},
    {"id": 39, "nome": "Jigglypuff", "tipo": "normale", "hp": 115, "attacco": 45},
    {"id": 54, "nome": "Psyduck", "tipo": "acqua", "hp": 50, "attacco": 52},
    {"id": 133, "nome": "Eevee", "tipo": "normale", "hp": 55, "attacco": 55},
]

# Esercizio 1
# Scrivi una funzione cerca_pokemon(lista, nome) 
# che cerca un pokemon per nome e restituisce True se esiste, False altrimenti. Quanto è O(?)?


# def cerca_pokemon(lista, nome):
#     for pokemon in lista:
#         if pokemon['nome'] == nome:
#             return True
#     else:
#         return False

# print(cerca_pokemon(pokemon, 'Charmander'))
# print(pokemon[0])  # dictionary
# print(pokemon[1]['nome']) # valore singolo nome  


# Esercizio 2
# Converti la lista in un dizionario con l'id come chiave. 
# Poi scrivi una funzione trova_pokemon(dizionario, id) che restituisce il pokemon completo dato un id. Quanto è O(?)?

# pokemon_dict = {}

# for n in pokemon:
#     pokemon_dict[n['id']] = n

# def trova_pokemon(dizionario, pokemon_id):
#     risultato = dizionario[pokemon_id]
#     return risultato
        
# print(trova_pokemon(pokemon_dict, 4))


# Esercizio 3
# Trova tutti i pokemon di tipo acqua e salvali in una nuova lista. Poi trova tutti i pokemon con attacco maggiore di 50.

tipo_acqua = []

forza = []

for pkmn in pokemon:
    if pkmn['tipo'] == 'acqua':
        tipo_acqua.append(pkmn)
    if pkmn['attacco'] > 50:
        forza.append(pkmn)

print(tipo_acqua)
print(len(tipo_acqua))
print(forza)
print(len(forza))