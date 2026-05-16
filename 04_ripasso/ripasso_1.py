# DATABASE POKEMON

mosse_pokemon = {
    "Pikachu": ["Fulmine", "Tuono", "Schiacciata", "Velocità"],
    "Charmander": ["Lanciafiamme", "Artiglio", "Brace"],
    "Squirtle": ["Idropompa", "Getto d'acqua", "Surf"],
    "Bulbasaur": ["Foglielama", "Assorbimento", "Raggio solare"],
    "Eevee": ["Tackle", "Coda", "Rapidità"],
    "Totodile": ["Idropompa", "Morso", "Surf"],
    "Cyndaquil": ["Brace", "Lanciafiamme", "Agilità"],
    "Chikorita": ["Foglielama", "Assorbimento", "Sintesi"],
}

pokemon = [
    {"id": 1, "nome": "Bulbasaur", "tipo": "erba", "hp": 45, "attacco": 49, "generazione": 1},
    {"id": 4, "nome": "Charmander", "tipo": "fuoco", "hp": 39, "attacco": 52, "generazione": 1},
    {"id": 7, "nome": "Squirtle", "tipo": "acqua", "hp": 44, "attacco": 48, "generazione": 1},
    {"id": 25, "nome": "Pikachu", "tipo": "elettro", "hp": 35, "attacco": 55, "generazione": 1},
    {"id": 39, "nome": "Jigglypuff", "tipo": "normale", "hp": 115, "attacco": 45, "generazione": 1},
    {"id": 152, "nome": "Chikorita", "tipo": "erba", "hp": 45, "attacco": 49, "generazione": 2},
    {"id": 155, "nome": "Cyndaquil", "tipo": "fuoco", "hp": 39, "attacco": 52, "generazione": 2},
    {"id": 158, "nome": "Totodile", "tipo": "acqua", "hp": 50, "attacco": 65, "generazione": 2},
    {"id": 172, "nome": "Pichu", "tipo": "elettro", "hp": 20, "attacco": 40, "generazione": 2},
    {"id": 133, "nome": "Eevee", "tipo": "normale", "hp": 55, "attacco": 55, "generazione": 1},
]
#Esercizio 7 — Complessità e pattern
# Hai questa funzione — cosa fa? Qual è la sua complessità?
# Poi riscrivila in modo più efficiente

# def funzione_misteriosa(lista_pokemon, tipo_cercato):
#     risultato = []
#     for p1 in lista_pokemon:
#         for p2 in lista_pokemon:
#             if p1["tipo"] == tipo_cercato and p1 == p2:
#                 risultato.append(p1["nome"])
#     return risultato

def funzione_misteriosa(lista_pokemon, tipo_cercato):
    risultato = []
    for pkmn in pokemon:
        if pkmn["tipo"] == tipo_cercato:
            risultato.append(pkmn["nome"])
    return risultato
    
print(funzione_misteriosa(pokemon, "fuoco"))
print(funzione_misteriosa(pokemon, "elettro"))
# O(n^2)
# Versione ottimizzata — qual è la nuova complessità?


