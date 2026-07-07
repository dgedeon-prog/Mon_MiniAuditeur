# MiniAuditeur

## Présentation

MiniAuditeur est un outil d'audit de sécurité défensif développé en Python dans le cadre du cours :

**Python pour la cybersécurité et le pentesting**

L'objectif est de réaliser un audit passif d'une cible autorisée afin d'identifier :

- les ports TCP exposés ;
- les bonnes pratiques de sécurité HTTP ;
- la validité d'un certificat TLS ;
- et de générer un rapport d'audit exploitable.

Le projet ne réalise aucune exploitation et respecte un fonctionnement strictement défensif.

---

# Fonctionnalités

## 1. Scanner de ports TCP

Le module permet :

- le scan d'une plage de ports configurable ;
- la détection des ports ouverts ;
- l'utilisation du multithreading pour accélérer le scan ;
- la gestion des timeouts réseau.

Technologies utilisées :

- socket Python
- concurrent.futures

---

## 2. Analyse des en-têtes HTTP

Le module analyse plusieurs en-têtes de sécurité :

- Strict-Transport-Security
- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy

Un score de sécurité est calculé sur 5 points.

---

## 3. Vérification TLS (Bonus)

Le module vérifie :

- la présence d'un certificat TLS ;
- la date d'expiration ;
- le nombre de jours restants avant expiration.

---

## 4. Génération de rapport

L'outil produit automatiquement un rapport Markdown contenant :

- la cible auditée ;
- la date de l'audit ;
- les ports ouverts ;
- les résultats HTTP ;
- les informations TLS.

---

# Architecture du projet

```
MiniAuditeur/

│
├── main.py
│
├── src/
│   ├── cli.py
│   ├── port_scanner.py
│   ├── http_analyzer.py
│   ├── report_generator.py
│   ├── tls_checker.py
│   └── utils.py
│
├── reports/
│
├── requirements.txt
│
└── README.md
```

---

# Installation

## 1. Cloner le projet

```bash
git clone <adresse_du_repository>
```

Puis :

```bash
cd MiniAuditeur
```

---

## 2. Création de l'environnement virtuel

Windows :

```powershell
python -m venv venv
```

Activation :

```powershell
venv\Scripts\activate
```

Linux :

```bash
python3 -m venv venv
```

Activation :

```bash
source venv/bin/activate
```

---

## 3. Installation des dépendances

```bash
pip install -r requirements.txt
```

---

# Utilisation

## Scanner une cible

Exemple :

```bash
python main.py --target scanme.nmap.org --ports 80-100
```

---

## Générer un rapport personnalisé

```bash
python main.py \
--target scanme.nmap.org \
--ports 80-100 \
--output reports/audit.md
```

---

# Exemple de sortie

```
====================================
      MiniAuditeur
====================================

Cible : scanme.nmap.org

Ports ouverts :

- 80


Analyse HTTP

Score sécurité : 0/5


Vérification TLS

Erreur TLS : service HTTPS indisponible


Rapport généré :
reports/audit.md
```

---

# Cibles utilisées pour les tests

Conformément au cadre légal du projet :

Les tests ont été réalisés uniquement sur :

- scanme.nmap.org (cible publique fournie par le projet Nmap)

Aucun test n'a été effectué sur une cible tierce sans autorisation.

---

# Dépendances

Le projet utilise :

- Python >= 3.10
- requests
- beautifulsoup4

Les autres bibliothèques utilisées appartiennent à la bibliothèque standard Python.

---

# Limites connues

- Le scanner identifie uniquement l'état des ports TCP.
- L'analyse HTTP dépend des informations fournies par le serveur.
- Certains serveurs bloquent les requêtes automatisées.
- La vérification TLS nécessite un service HTTPS actif sur le port 443.

---

# Auteur

Projet réalisé dans le cadre du cours :

**Python pour la cybersécurité et le pentesting**