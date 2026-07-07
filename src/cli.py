import argparse

from src.port_scanner import scan_ports
from src.http_analyzer import analyze_url
from src.report_generator import generate_report
from src.tls_checker import check_tls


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

    # Découpage de la plage de ports
    start_port, end_port = map(int, args.ports.split("-"))

    print("====================================")
    print("      MiniAuditeur")
    print("====================================")

    print(f"\nCible : {args.target}")
    print(f"Plage de ports : {start_port}-{end_port}")

    # ==========================
    # MODULE 1 : Scanner de ports
    # ==========================

    open_ports = scan_ports(
        args.target,
        start_port,
        end_port
    )

    print("\n========== Résumé du scan ==========")

    if open_ports:
        print("Ports ouverts :")

        for port in open_ports:
            print(f" - {port}")

    else:
        print("Aucun port ouvert trouvé.")


    # ==========================
    # MODULE 2 : Analyse HTTP
    # ==========================

    print("\n========== Analyse HTTP ==========")

    url = f"https://{args.target}"

    http_result = analyze_url(url)

    if "error" in http_result:

        print(f"Erreur : {http_result['error']}")

    else:

        print(f"URL analysée : {http_result['url']}")
        print(f"Code HTTP : {http_result['status_code']}")

        print(
            f"Score de sécurité : "
            f"{http_result['score']}/{http_result['max_score']}"
        )

        print("\nEn-têtes de sécurité :")

        for header, present in http_result["headers"].items():

            statut = "Présent ✅" if present else "Absent ❌"

            print(f"{header} : {statut}")


    # ==========================
    # MODULE 3 : Génération rapport
    # ==========================

    generate_report(
        args.target,
        open_ports,
        http_result,
        args.output
    )

    print(
        f"\nRapport généré : {args.output}"
    )
    # ==========================
    # BONUS : Vérification TLS
    # ==========================

    print("\n========== Vérification TLS ==========")

    tls_result = check_tls(args.target)


    if tls_result["error"]:

        print(
            f"Erreur TLS : {tls_result['error']}"
        )

    else:

        print("Certificat TLS valide ✅")

        print(
            f"Expiration : "
            f"{tls_result['expiration']}"
        )

        print(
            f"Jours restants : "
            f"{tls_result['days_remaining']} jours"
        )


    print("\nAudit terminé.")