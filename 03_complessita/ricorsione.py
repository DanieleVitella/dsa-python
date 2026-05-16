# Ricorsione — una funzione che chiama se stessa
# L'idea è semplice: invece di usare un loop, una funzione risolve un problema risolvendo una versione più piccola dello 
# stesso problema.
# Il modo più intuitivo per capirla è con un esempio che conosci già — il fattoriale:
# 5! = 5 × 4 × 3 × 2 × 1
#    = 5 × 4!
#         = 4 × 3!
#              = 3 × 2!
#                   = 2 × 1!
#                        = 1  ← caso base
# Ogni step riduce il problema di uno — finché non arrivi al caso base.
# pythondef fattoriale(n):
#     # Caso base — quando smetti di richiamare la funzione
#     if n == 1:
#         return 1
    
#     # Caso ricorsivo — richiama se stessa con n più piccolo
#     return n * fattoriale(n - 1)

# print(fattoriale(5))  # 120

# Le due regole della ricorsione
# Ogni funzione ricorsiva deve avere sempre queste due parti:
# 1. Caso base — la condizione di uscita. Senza di essa la funzione si richiama all'infinito e Python crasha con RecursionError.
# 2. Caso ricorsivo — la chiamata a se stessa con un input più piccolo, che si avvicina al caso base.
# pythondef fattoriale(n):
#     if n == 1:              # ← caso base — STOP
#         return 1
#     return n * fattoriale(n - 1)  # ← caso ricorsivo — si avvicina a 1

# Ricorsione vs Loop — quando usare quale
# python# Stesso risultato — approcci diversi

# # Con loop — O(n), più efficiente in memoria
# def fattoriale_loop(n):
#     risultato = 1
#     for i in range(1, n + 1):
#         risultato *= i
#     return risultato

# # Con ricorsione — O(n), più elegante ma usa più memoria
# def fattoriale_ricorsivo(n):
#     if n == 1:
#         return 1
#     return n * fattoriale(n - 1)


# Pattern ricorrenti — i tre che vedi ovunque
# Questi sono pattern che si ripetono in problemi diversi. Riconoscerli ti fa risolvere problemi nuovi molto più velocemente.
# 
# Pattern 1 — Two Pointer
# Due indici che si muovono sulla stessa lista. Trasforma molti problemi O(n²) in O(n).
# python# Problema: trova due numeri che sommano a target
# # Soluzione naive — O(n²)
# def due_somme_lento(lista, target):
#     for i in range(len(lista)):
#         for j in range(i + 1, len(lista)):
#             if lista[i] + lista[j] == target:
#                 return (lista[i], lista[j])

# # Soluzione two pointer — O(n) se lista ordinata
# def due_somme_veloce(lista_ordinata, target):
#     sinistra = 0
#     destra = len(lista_ordinata) - 1
    
#     while sinistra < destra:
#         somma = lista_ordinata[sinistra] + lista_ordinata[destra]
#         if somma == target:
#             return (lista_ordinata[sinistra], lista_ordinata[destra])
#         elif somma < target:
#             sinistra += 1   # somma troppo piccola, sposta sinistra
#         else:
#             destra -= 1     # somma troppo grande, sposta destra
    
#     return None

# numeri = [1, 3, 5, 7, 9, 11]
# print(due_somme_veloce(numeri, 10))  # (1, 9) oppure (3, 7)
# 
# Pattern 2 — Hash Map per lookup O(1)
# Invece di cercare nella lista, costruisci un dizionario per accesso istantaneo.
# python# Problema: trova se esistono duplicati in una lista
# # Soluzione naive — O(n²)
# def ha_duplicati_lento(lista):
#     for i in range(len(lista)):
#         for j in range(i + 1, len(lista)):
#             if lista[i] == lista[j]:
#                 return True
#     return False

# # Soluzione hash map — O(n)
# def ha_duplicati_veloce(lista):
#     visti = set()
#     for elemento in lista:
#         if elemento in visti:   # O(1) — hash
#             return True
#         visti.add(elemento)
#     return False

# print(ha_duplicati_veloce([1, 2, 3, 2, 5]))  # True
# print(ha_duplicati_veloce([1, 2, 3, 4, 5]))  # False
# 
# Pattern 3 — Sliding Window
# Una finestra di dimensione fissa che scorre sulla lista. Evita di ricalcolare tutto da zero ad ogni step.
# python# Problema: trova la somma massima di k elementi consecutivi
# def somma_massima(lista, k):
#     # Calcola la prima finestra
#     somma_corrente = sum(lista[:k])
#     massimo = somma_corrente
    
#     # Scorri spostando la finestra di uno
#     for i in range(k, len(lista)):
#         somma_corrente += lista[i]        # aggiungi nuovo elemento
#         somma_corrente -= lista[i - k]    # rimuovi elemento uscito
#         massimo = max(massimo, somma_corrente)
    
#     return massimo

# numeri = [2, 1, 5, 1, 3, 2]
# print(somma_massima(numeri, 3))  # 9 — [5, 1, 3]



# ESERCIZIO 1 — Ricorsione
# Scrivi una funzione ricorsiva che calcola
# la somma di tutti i numeri da 1 a n
# somma(4) = 4 + 3 + 2 + 1 = 10
# somma(1) = 1

# def somma(n):
#     if n == 1:
#         return 1
#     else:
#         return n + somma(n-1)
        

# print(somma(3))
# print(somma(5))

# ESERCIZIO 2 — Two Pointer
# Data una lista ordinata, rimuovi i duplicati
# senza usare set — usa due pointer
# input:  [1, 1, 2, 3, 3, 4]
# output: [1, 2, 3, 4]

# list = [1, 1, 2, 3, 3, 4]

# def remove_duplicate(lista):
    
#     output = []

#     for i in lista:
#         if not output or output[-1] != i:
#             output.append(i)
            
#     return output

# print(remove_duplicate(list))



# ESERCIZIO 3 — Hash Map
# Data una lista di pokemon con le loro mosse,
# trova quali pokemon conoscono la mossa "Fulmine"
pokemon_mosse = {
    "Pikachu": ["Fulmine", "Tuono", "Schiacciata"],
    "Charmander": ["Lanciafiamme", "Artiglio"],
    "Raichu": ["Fulmine", "Megavolt"],
    "Squirtle": ["Idropompa", "Getto d'acqua"],
    "Jolteon": ["Fulmine", "Tuono", "Velocità"],
}



lista = []
for pokemon, mosse in pokemon_mosse.items():
    if "Fulmine" in mosse:
        lista.append(pokemon)

print(lista)