import ssl
import socket
from datetime import datetime


def check_tls(domain):
    """
    Vérifie le certificat TLS d'un domaine.
    """

    result = {
        "domain": domain,
        "valid": False,
        "expiration": None,
        "days_remaining": None,
        "error": None
    }

    try:

        context = ssl.create_default_context()

        with socket.create_connection(
            (domain, 443),
            timeout=5
        ) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=domain
            ) as secure_socket:

                certificate = secure_socket.getpeercert()


        expiration_date = datetime.strptime(
            certificate["notAfter"],
            "%b %d %H:%M:%S %Y %Z"
        )


        days_remaining = (
            expiration_date - datetime.now()
        ).days


        result["valid"] = True
        result["expiration"] = (
            expiration_date.strftime("%d/%m/%Y")
        )
        result["days_remaining"] = days_remaining


    except Exception as e:

        result["error"] = str(e)


    return result