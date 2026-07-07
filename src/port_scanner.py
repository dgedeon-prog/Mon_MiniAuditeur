import socket

from concurrent.futures import ThreadPoolExecutor, as_completed
import socket

def scan_port(host, port, timeout=1):
    """
    Teste un port TCP.
    Retourne True si le port est ouvert, sinon False.
    """

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)

            result = sock.connect_ex((host, port))

            return result == 0

    except socket.gaierror:
        print("Erreur : nom d'hôte introuvable.")
        return False

    except socket.timeout:
        return False

    except Exception as e:
        print(f"Erreur : {e}")
        return False
    
def scan_ports(host, start_port, end_port):
    """
    Scanne une plage de ports en parallèle.
    """

    open_ports = []

    print(f"\nScan de {host}")
    print(f"Ports : {start_port}-{end_port}\n")

    with ThreadPoolExecutor(max_workers=100) as executor:

        futures = {
            executor.submit(scan_port, host, port): port
            for port in range(start_port, end_port + 1)
        }

        for future in as_completed(futures):

            port = futures[future]

            try:
                if future.result():
                    print(f"[OUVERT] Port {port}")
                    open_ports.append(port)

            except Exception as e:
                print(f"Erreur sur le port {port} : {e}")

    open_ports.sort()

    return open_ports