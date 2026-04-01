# Agent d'Application Automatique

Test technique en IA Agentique. Robot qui automatise les candidatures sur des sites d'emploi.

## Ce que ça fait

1. Charge ton profil depuis `user_profile.json` (nom, email, CV, compétences...)
2. Ouvre Chrome et accède à l'offre
3. Remplit automatiquement le formulaire
4. Upload le CV et génère un message de motivation
5. Attend ta validation avant d'envoyer

## Installation
```bash
pip install -r requirements.txt
```

## Utilisation
```bash
python apply_agent.py
```

## Configuration

Remplis `user_profile.json` avec tes infos personnelles, ton expérience et le chemin vers ton CV.

## Architecture

- **UserProfile** : charge le profil JSON et génère les messages
- **ApplicationAgent** : contrôle Chrome et remplit les formulaires

## Test effectué sur

Site cible : https://sigplc.nous-recrutons.fr/

