# Rapport de projet — MiniAuditeur

## 1. Présentation du projet

Dans le cadre du cours « Python pour la cybersécurité et le pentesting », nous avons réalisé un mini-auditeur de sécurité en Python.

L'objectif était de développer un outil défensif permettant d'analyser l'exposition d'une cible autorisée, sans effectuer d'exploitation ou de modification du système audité.

L'outil développé permet :

- le scan de ports TCP ;
- l'analyse des en-têtes HTTP de sécurité ;
- la vérification d'un certificat TLS ;
- la génération automatique d'un rapport d'audit.

Le projet respecte une approche passive conforme aux principes d'un audit de sécurité.

---

# 2. Choix techniques

## Langage utilisé

Le langage choisi est Python 3.10+.

Python a été sélectionné pour :

- sa simplicité d'utilisation ;
- ses nombreuses bibliothèques réseau ;
- sa rapidité de développement ;
- son utilisation fréquente dans le domaine de la cybersécurité.

---

## Architecture du projet

Le projet a été organisé en plusieurs modules afin de respecter le principe de séparation des responsabilités.

Architecture :

- `cli.py` : gestion de l'interface utilisateur ;
- `port_scanner.py` : scan des ports TCP ;
- `http_analyzer.py` : analyse des en-têtes HTTP ;
- `tls_checker.py` : vérification TLS ;
- `report_generator.py` : création du rapport ;
- `main.py` : point d'entrée du programme.

Cette organisation facilite la maintenance et l'évolution du projet.

---

# 3. Fonctionnalités réalisées

## Scanner de ports TCP

Le premier module permet de tester une plage de ports sur une cible donnée.

La bibliothèque `socket` est utilisée afin d'établir des connexions TCP.

Un système multithread basé sur `ThreadPoolExecutor` a été ajouté afin d'améliorer les performances du scan.

Les résultats permettent d'identifier les ports ouverts.

---

## Analyse HTTP

Le deuxième module utilise la bibliothèque `requests`.

Les en-têtes suivants sont vérifiés :

- Strict-Transport-Security ;
- Content-Security-Policy ;
- X-Frame-Options ;
- X-Content-Type-Options ;
- Referrer-Policy.

Un score simple sur 5 est calculé selon la présence des bonnes pratiques de sécurité.

---

## Vérification TLS

La fonctionnalité bonus consiste à vérifier un certificat TLS.

Le module contrôle :

- la disponibilité du service HTTPS ;
- la date d'expiration du certificat ;
- le nombre de jours restants.

---

## Génération du rapport

Les différents résultats sont regroupés dans un rapport Markdown contenant :

- la date de l'audit ;
- la cible analysée ;
- les ports ouverts ;
- le score HTTP ;
- les informations TLS.

---

# 4. Difficultés rencontrées

## Gestion des erreurs réseau

Une difficulté importante a été la gestion des erreurs liées aux connexions réseau.

Certaines cibles peuvent :

- refuser une connexion ;
- ne pas proposer HTTPS ;
- répondre lentement.

Des mécanismes de timeout et de gestion d'exceptions ont donc été ajoutés afin d'éviter l'arrêt brutal du programme.

---

## Organisation du code

Une attention particulière a été portée à la séparation des modules afin d'éviter un programme monolithique.

Cette organisation permet également de tester chaque fonctionnalité indépendamment.

---

# 5. Cadre légal et éthique

Les tests ont été réalisés uniquement sur des cibles autorisées.

Cible utilisée :

- scanme.nmap.org

Cette cible est fournie par le projet Nmap pour permettre l'apprentissage du scan réseau.

Aucune exploitation, modification ou attaque n'a été réalisée.

L'outil fonctionne uniquement en lecture et analyse d'informations accessibles publiquement.

---

# 6. Limites connues

L'outil possède certaines limites :

- il ne réalise pas d'exploitation de vulnérabilité ;
- il analyse uniquement les ports TCP ;
- le score HTTP reste indicatif ;
- certains serveurs peuvent bloquer les requêtes automatisées ;
- la vérification TLS nécessite un service HTTPS actif.

---

# 7. Conclusion

Ce projet nous a permis de mettre en pratique plusieurs compétences liées au développement Python appliqué à la cybersécurité.

La réalisation de cet outil nous a permis de comprendre :

- la manipulation réseau avec Python ;
- les requêtes HTTP ;
- la gestion des erreurs ;
- la structuration d'un projet logiciel ;
- la production d'un livrable d'audit.

Le résultat final est un outil simple, fonctionnel et conforme à une démarche d'audit défensif.