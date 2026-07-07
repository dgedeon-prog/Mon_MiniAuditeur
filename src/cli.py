import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="MiniAuditeur - Outil d'audit de sécurité (projet pédagogique)"
    )

    parser.add_argument(
        "--target",
        required=True,
        help="Cible à scanner (IP ou nom de domaine)"
    )

    parser.add_argument(
        "--ports",
        default="1-100",
        help="Plage de ports à scanner (ex: 20-80)"
    )

    parser.add_argument(
        "--output",
        default="report.md",
        help="Nom du fichier de rapport généré"
    )

    return parser.parse_args()

def run():

    args = parse_args()

    start_port, end_port = map(int, args.ports.split("-"))

    print("====================================")
    print(" MiniAuditeur")
    print("====================================")

    open_ports = scan_ports(
        args.target,
        start_port,
        end_port
    )

    print("\nRésumé")

    if open_ports:

        print("Ports ouverts :")

        for port in open_ports:

            print(f"- {port}")

    else:

        print("Aucun port ouvert trouvé.")

from src.port_scanner import scan_ports

