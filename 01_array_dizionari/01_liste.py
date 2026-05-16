# Lista o Array
frutti = ["mela", "banana", "arancia", "kiwi"]

# Accesso per indice, velocissimo O(1); il computer sa dove guardare perchè
# gli dai l'indice lista[n]

print(frutti[0]) # mela
print(frutti[2]) # arancia
print(frutti[-1]) # kiwi

# O(1) tempo costante non dipende da quanti dati ci sono
# O(n) devi potenzialmente fare una scansione di tutti i dati

# O(1) - accesso diretto, sempre ugualmente veloce
primo = frutti[0]

# O(n) - ricerca lineare, più lenta con liste grandi
def contiene(lista, elemento):
    for item in lista:
        if item == elemento:
            return True
    return False

print(contiene(frutti, "kiwi")) # True
print(contiene(frutti, "mango")) # False