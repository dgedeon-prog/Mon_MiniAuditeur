import requests


SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
]


def analyze_url(url):
    """
    Analyse les en-têtes HTTP de sécurité d'une URL.
    """

    try:

        response = requests.get(
            url,
            timeout=5
        )

    except requests.exceptions.RequestException:

        # Tentative en HTTP si HTTPS échoue
        if url.startswith("https://"):

            url = url.replace(
                "https://",
                "http://"
            )

            try:

                response = requests.get(
                    url,
                    timeout=5
                )

            except requests.exceptions.RequestException as e:

                return {
                    "url": url,
                    "error": str(e)
                }

        else:

            return {
                "url": url,
                "error": "Connexion impossible"
            }


    headers = response.headers


    result = {
        "url": url,
        "status_code": response.status_code,
        "headers": {},
        "score": 0,
        "max_score": len(SECURITY_HEADERS)
    }


    for header in SECURITY_HEADERS:

        present = header in headers

        result["headers"][header] = present


        if present:
            result["score"] += 1


    return result