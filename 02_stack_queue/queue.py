# Queue — la coda
# Una queue funziona come una fila al supermercato — il primo che entra è il primo che esce. Non puoi saltare la fila.
# In informatica si chiama FIFO — First In, First Out.
# Esempi reali:

# Notifiche — vengono mostrate nell'ordine in cui arrivano
# Stampa documenti — la stampante processa i documenti in ordine di arrivo
# Messaggi WhatsApp — vengono consegnati nell'ordine in cui sono stati inviati
# Richieste a un server — quando arrivano troppe richieste, vengono messe in coda e processate in ordine

# STACK (LIFO)          QUEUE (FIFO)
                      
# aggiungi →  [ c ]     aggiungi →  [ a | b | c ]  → esce
#             [ b ]     
#             [ a ]     il primo entrato è il primo ad uscire
# il primo ad uscire
# è l'ultimo entrato


from collections import deque

# coda = deque()

# # Aggiungi in fondo — enqueue
# coda.append("primo")
# coda.append("secondo")
# coda.append("terzo")

# print(coda)  # deque(['primo', 'secondo', 'terzo'])

# # Togli dalla testa — dequeue
# prossimo = coda.popleft()
# print(prossimo)  # "primo"
# print(coda)      # deque(['secondo', 'terzo'])


from collections import deque

notifiche = deque()

# Implementa queste funzioni:

def nuova_notifica(messaggio):
    # Aggiunge una notifica in coda
    notifiche.append(messaggio)
    pass

def leggi_notifica():
    # Legge e rimuove la prima notifica (la più vecchia)
    if len(notifiche) < 1:
        print("Nessuna notifica")
    else:
        ultima = notifiche.popleft()
        print(ultima)
    # Se non ci sono notifiche stampa "Nessuna notifica"
    pass

def quante_notifiche():
    # Stampa quante notifiche ci sono in attesa
    n_notifiche = len(notifiche)
    print(f"Notifiche in attesa:{n_notifiche}")
    pass

# Quando funziona, questo codice deve produrre:
nuova_notifica("Messaggio da Marco")
nuova_notifica("Like di Luca")
nuova_notifica("Commento di Anna")
quante_notifiche()   # "Notifiche in attesa: 3"
leggi_notifica()     # "Messaggio da Marco"
leggi_notifica()     # "Like di Luca"
quante_notifiche()   # "Notifiche in attesa: 1"
leggi_notifica()     # "Commento di Anna"
leggi_notifica()     # "Nessuna notifica"