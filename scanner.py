import socket

# Cible : Localhost (votre propre machine pour le test)
target = "127.0.0.1"

def scan_ports(ip):
    print(f"--- Début du scan sur : {ip} ---")
    # Tester les ports les plus courants (80: HTTP, 443: HTTPS, 21: FTP, etc.)
    common_ports = [21, 22, 23, 25, 53, 80, 110, 443]
    
    for port in common_ports:
        # Création d'un socket TCP
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1) # Attente de 1 seconde
        result = sock.connect_ex((ip, port))
        
        if result == 0:
            print(f"[+] Port {port} : OUVERT")
        else:
            print(f"[-] Port {port} : FERMÉ")
        sock.close()

if __name__ == "__main__":
    scan_ports(target)
