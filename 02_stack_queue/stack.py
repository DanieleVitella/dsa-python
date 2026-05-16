# Stack — la pila
# Uno stack funziona come una pila di piatti — puoi solo aggiungere e togliere dal cima. L'ultimo piatto che metti è il 
# primo che togli.
# In informatica questo si chiama LIFO — Last In, First Out.
# Esempi reali che usi ogni giorno:

# Cmd+Z — ogni azione viene "impilata", annulla toglie l'ultima
# Cronologia del browser — il tasto "indietro" torna all'ultima pagina visitata
# Call stack — quando Python esegue funzioni, le impila una sopra l'altra


stack = []

# Aggiungi in cima — push
stack.append("azione_1")
stack.append("azione_2")
stack.append("azione_3")

print(stack)  # ["azione_1", "azione_2", "azione_3"]

# Togli dalla cima — pop
ultima = stack.pop()
print(ultima)  # "azione_3"
print(stack)   # ["azione_1", "azione_2"]

# Esercizio

# Struttura di partenza
cronologia = []
testo_corrente = ""

# Dovrai implementare queste funzioni:

def scrivi(testo):
    global cronologia, testo_corrente
    # Aggiunge il testo corrente alla cronologia
    cronologia.append(testo)
    # Aggiorna testo_corrente
    testo_corrente = testo
    pass

def annulla():
    global testo_corrente
    # Torna allo stato precedente (come Cmd+Z)
    if len(cronologia) < 1:
        print("Non c'è niente da annullare")
    else:
        precedente = cronologia.pop()
        testo_corrente = precedente
        
    # Se non c'è niente da annullare, stampa "Niente da annullare"

    pass

def stato_attuale():
    # Stampa il testo corrente
    print(testo_corrente)
    pass

# Quando funziona, questo codice deve produrre:
scrivi("Ciao")
scrivi("Ciao mondo")
scrivi("Ciao mondo!")
stato_attuale()   # "Ciao mondo!"
annulla()
stato_attuale()   # "Ciao mondo"
annulla()
stato_attuale()   # "Ciao"
annulla()
stato_attuale()   # ""
annulla()         # "Niente da annullare"