# PyAudit-Scanner

Outil de reconnaissance et d'audit de sécurité automatisé. Il scanne les ports réseau d'une cible et vérifie la présence des en-têtes HTTP de sécurité.

---

## Ce que fait l'outil

- **Scan réseau** : détecte les ports ouverts (22, 80, 443, 8080) et identifie les services/versions qui tournent derrière
- **Audit web** : vérifie la présence des en-têtes HTTP de sécurité essentiels

---

## Prérequis

- Docker installé sur ta machine

Pour vérifier :
```bash
docker --version
```

Si Docker n'est pas installé (Linux) :
```bash
sudo apt-get update && sudo apt-get install docker.io
```

---

## Installation

**1. Cloner ou télécharger le projet, puis se placer dans le dossier :**
```bash
cd /chemin/vers/pyaudit-scanner
```

**2. Construire l'image Docker :**
```bash
sudo docker build -t pyaudit-scanner .
```

> Cette étape est à faire une seule fois. Docker télécharge Python, installe Nmap et les dépendances.

---

## Utilisation

```bash
sudo docker run --rm -t pyaudit-scanner <cible>
```

**Exemples :**
```bash
sudo docker run --rm -t pyaudit-scanner example.com
sudo docker run --rm -t pyaudit-scanner https://google.com
sudo docker run --rm -t pyaudit-scanner 192.168.1.1
```

> Le flag `-t` est nécessaire pour afficher les couleurs dans le terminal.

---

## Résultats

L'outil affiche deux sections :

**Scan des ports**
- 🟢 Vert — port ouvert + service détecté + version
- 🔴 Rouge — port fermé ou inaccessible

**En-têtes HTTP**
- 🟢 Vert — en-tête présent (bonne pratique de sécurité)
- 🔴 Rouge — en-tête manquant (risque potentiel)

En-têtes vérifiés :

| En-tête | Protection contre |
|---|---|
| `Content-Security-Policy` | Injections XSS |
| `X-Frame-Options` | Clickjacking |
| `Strict-Transport-Security` | SSL stripping |
| `X-Content-Type-Options` | Détection MIME malveillante |

---

## Structure du projet

```
pyaudit-scanner/
├── Dockerfile          # Recette de construction du conteneur
├── pyaudit.py          # Script principal
├── requirements.txt    # Dépendances Python
└── README.md           # Ce fichier
```

---

## Dépendances Python

| Package | Rôle |
|---|---|
| `python-nmap` | Interface Python pour Nmap |
| `requests` | Requêtes HTTP |
| `colorama` | Couleurs dans le terminal |

---

## Problèmes fréquents

**Les couleurs ne s'affichent pas**
→ Ajouter le flag `-t` à la commande `docker run`

**Permission refusée sur Docker**
→ Ajouter ton utilisateur au groupe docker :
```bash
sudo usermod -aG docker $USER
```
Puis se déconnecter/reconnecter.

**La cible semble injoignable**
→ Normal pour les hôtes qui bloquent les pings. Le flag `-Pn` de Nmap gère ce cas automatiquement.
