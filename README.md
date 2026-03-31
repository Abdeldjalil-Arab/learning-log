# 🔐 Python Network Port Scanner

Ce projet représente ma première application concrète en cybersécurité, réalisée dans le cadre de mon auto-formation en réseaux et en programmation Python.

## 🎯 Objectif

L’objectif de ce projet est de comprendre :
- Le fonctionnement des connexions réseau (TCP)
- Le rôle des ports dans la communication
- Les bases du scan de ports utilisé en cybersécurité (phase de reconnaissance)

## ⚙️ Fonctionnalités

- Scan d’une adresse IP cible
- Choix d’une plage de ports
- Scan multi-thread (plus rapide)
- Affichage des ports ouverts

## 🛠️ Technologies utilisées

- Python
- socket (programmation réseau)
- argparse (gestion des arguments)
- threading (optimisation des performances)

## ▶️ Utilisation

Exécutez le script avec les paramètres suivants :

```bash
python port_scanner.py --target 127.0.0.1 --ports 20-100
