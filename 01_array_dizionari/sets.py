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
# Crea un set con tutti i tipi unici presenti nella lista. Non scriverli a mano — estraili dalla lista con un loop.
# set_tipi = set()

# for pkmn in pokemon:
    
#     set_tipi.add(pkmn['tipo'])

# print(set_tipi)




# Esercizio 2
# Hai questi due team di pokemon:
# team_ash = {"Pikachu", "Squirtle", "Bulbasaur", "Charmander"}
# team_misty = {"Squirtle", "Psyduck", "Jigglypuff", "Starmie"}

# Trova i pokemon che hanno entrambi
# Trova tutti i pokemon tra i due team senza ripetizioni
# Trova i pokemon che ha solo Ash e non Misty

# entrambi = (team_ash & team_misty)
# tutti = (team_ash | team_misty)
# ash = (team_ash - team_misty)

# print(entrambi)
# print(tutti)
# print(ash)



# Esercizio 3
# Scrivi una funzione pokemon_unici(lista1, lista2) 
# che prende due liste di nomi di pokemon e restituisce un set con i nomi che appaiono in una lista ma non nell'altra.

lista1 = ["Pikachu", "Bulbasaur", "Charmander", "Eevee"]
lista2 = ["Pikachu", "Squirtle", "Eevee", "Mewtwo"]

def pokemon_unici(lista_x, lista_y):
    set_x = set(lista_x)
    set_y = set(lista_y)
    unici = (set_x ^ set_y)
    return unici

print(pokemon_unici(lista1, lista2))

