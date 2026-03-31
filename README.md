# ATM-Token-Ring
SISTEMA DI TRANSAZIONI BANCARIE DISTRIBUITE CON MUTUA ESCLUSIONE A TOKEN RING
Questo progetto implementa un sistema distribuito di transazioni bancarie composto da 4 nodi indipendenti (ATM) che comunicano su rete locale (localhost). La coerenza dei dati e l'accesso al saldo condiviso sono garantiti dall'algoritmo di mutua esclusione Token Ring.
# Obiettivo del Progetto
Dimostrare la gestione della Sezione Critica in un ambiente senza memoria condivisa. Ogni nodo è un processo separato; l'unico modo per conoscere e modificare il saldo bancario è ricevere il "Token" (un pacchetto JSON) dal nodo precedente nell'anello logico.
# Tecnologie Utilizzate
•	Linguaggio: Python 3.x
•	Comunicazione: Socket TCP/IP (modulo socket)
•	Formato Dati: JSON (modulo json) per la serializzazione del token.
# Architettura del Sistema
I nodi sono organizzati in un anello logico unidirezionale: ATM1 (Porta 5001) → ATM2 (5002) → ATM3 (5003) → ATM4 (5004) → ATM1 (5001)
Caratteristiche Principali:
1.	Mutua Esclusione: Solo il nodo che possiede il token può visualizzare il saldo e richiedere un'operazione (Deposito/Prelievo).
2.	Passaggio del Token: Se un nodo non ha transazioni pendenti, inoltra immediatamente il token al successore.
3.	Resilienza all'avvio: Il sistema include una logica di retry (tentativi ciclici) per permettere l'avvio dei terminali in tempi diversi senza crash del socket.
# Istruzioni di Esecuzione
Per simulare il sistema, apri 4 finestre del terminale e avvia i nodi nel seguente ordine (per permettere la corretta concatenazione dei socket):

# Terminale 4
py atm.py 4 5004 5001 false
# Terminale 3
py atm.py 3 5003 5004 false
# Terminale 2
py atm.py 2 5002 5003 false
# Terminale 1 (Inizializzatore del Token)
py atm.py 1 5001 5002 true

# Logging e Monitoraggio
Ogni nodo stampa a video lo stato corrente per facilitare il debug e la verifica:
•	Ricezione del token: Il nodo entra in Sezione Critica.
•	Inizio della transazione: L'utente interagisce con il saldo.
•	Fine della transazione: Il saldo viene aggiornato nel pacchetto.
•	Inoltro del token: Il permesso di accesso viene ceduto al nodo successivo.
# Struttura del Repository
•	atm.py: Codice sorgente principale.
•	README.md: Documentazione del progetto.
•	demo-atm.7z: Cartella compressa che contiente il video dimostrativo dell'esecuzione (demo-atm.mp4).

