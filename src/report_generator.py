from datetime import datetime


def generate_report(target, open_ports, http_result, filename):
    """
    Génère un rapport Markdown d'audit.
    """

    date = datetime.now().strftime("%d/%m/%Y %H:%M")


    with open(filename, "w", encoding="utf-8") as file:

        file.write("# Rapport MiniAuditeur\n\n")

        file.write(
            f"**Date de l'audit :** {date}\n\n"
        )


        file.write("## Cible auditée\n\n")

        file.write(
            f"{target}\n\n"
        )


        file.write("## Scan des ports\n\n")


        if open_ports:

            file.write(
                "### Ports ouverts :\n\n"
            )

            for port in open_ports:

                file.write(
                    f"- Port {port}\n"
                )

        else:

            file.write(
                "Aucun port ouvert détecté.\n"
            )


        file.write("\n\n## Analyse HTTP\n\n")


        if "error" in http_result:

            file.write(
                f"Erreur : {http_result['error']}\n"
            )

        else:

            file.write(
                f"URL analysée : {http_result['url']}\n\n"
            )

            file.write(
                f"Code HTTP : {http_result['status_code']}\n\n"
            )

            file.write(
                f"Score sécurité : "
                f"{http_result['score']}/"
                f"{http_result['max_score']}\n\n"
            )


            file.write(
                "### En-têtes de sécurité\n\n"
            )


            for header, present in http_result["headers"].items():

                status = "Présent" if present else "Absent"

                file.write(
                    f"- {header} : {status}\n"
                )


        file.write("\n\n## Conclusion\n\n")

        file.write(
            "Audit terminé. "
            "Une analyse manuelle complémentaire "
            "peut être réalisée."
        )