import socket
import json
import time
import sys

# Struttura del messaggio Token
# { "token": True, "balance": 1000, "last_transaction": "None" }

class ATMNode:
    def __init__(self, node_id, port, next_node_port, has_token=False):
        self.node_id = node_id
        self.port = port
        self.next_node_port = next_node_port
        self.has_token = has_token
        self.balance = 0 

    def start(self):
        # Setup del server per ricevere il token
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind(('localhost', self.port))
        server.listen(5)
        
        print(f"[ATM{self.node_id}] Avviato sulla porta {self.port}...")

        # Se ATM1 ha il token iniziale, inizia il ciclo
        if self.has_token:
            print(f"[ATM{self.node_id}] Possiede il token iniziale.")
            self.execute_logic(1000) # Saldo iniziale 1000 [cite: 64]

        while True:
            conn, addr = server.accept()
            data = conn.recv(1024).decode('utf-8')
            if data:
                msg = json.loads(data)
                print(f"[ATM{self.node_id}] Ricezione del token") # [cite: 99]
                self.execute_logic(msg['balance'])
            conn.close()

    def execute_logic(self, current_balance):
        self.balance = current_balance
        
        # Simula la decisione di fare una transazione (Sezione Critica)
        # In un'app reale, qui controlleresti se c'è una richiesta pendente
        action = input(f"Saldo attuale: {self.balance}. Eseguire transazione? (d=deposito/p=prelievo/n=no): ")
        
        if action in ['d', 'p']:
            print(f"[ATM{self.node_id}] Inizio della transazione") # [cite: 101]
            amount = int(input("Inserisci importo: "))
            
            if action == 'd':
                self.balance += amount
            elif action == 'p' and self.balance >= amount:
                self.balance -= amount
            else:
                print("Operazione non valida o saldo insufficiente.")
            
            print(f"[ATM{self.node_id}] Fine della transazione. Saldo aggiornato: {self.balance}") # [cite: 102, 103]
        else:
            print(f"[ATM{self.node_id}] Nessuna transazione richiesta.")

        # Inoltro del token
        self.forward_token()

    def forward_token(self):
        time.sleep(1) # Delay per leggibilità log
        token_data = {"balance": self.balance}
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect(('localhost', self.next_node_port))
                s.sendall(json.dumps(token_data).encode('utf-8'))
                print(f"[ATM{self.node_id}] Inoltro del token a porta {self.next_node_port}") # [cite: 100]
        except ConnectionRefusedError:
            print(f"Errore: Il nodo successivo (porta {self.next_node_port}) non è attivo.")

if __name__ == "__main__":
    # Esempio lancio: python atm.py 1 5001 5002 True
    id = int(sys.argv[1])
    p = int(sys.argv[2])
    next_p = int(sys.argv[3])
    init_token = sys.argv[4].lower() == 'true'
    
    node = ATMNode(id, p, next_p, init_token)
    node.start()
    