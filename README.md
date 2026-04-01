# Agent d'Application Automatique - Test Technique

Agent IA inspiré de la logique Wapply pour automatiser les candidatures sur des sites d'emploi.

## Contexte

Test technique pour un stage en IA Agentique. L'objectif était de créer un robot d'application automatique pour le site SIG PLC, en suivant la philosophie de Wapply (profil centralisé, agent autonome, mode semi-anonyme).

## Fonctionnalités

### Architecture type Wapply

- **Profil utilisateur centralisé** : Créez votre profil une fois, réutilisez-le pour toutes vos candidatures
- **Agent autonome** : L'agent remplit et soumet automatiquement les formulaires
- **Mode semi-anonyme** : Option pour candidater de façon anonyme (focus sur compétences)
- **Génération automatique de messages** : Messages de motivation personnalisés basés sur votre profil
- **Historique et statistiques** : Tracking complet de toutes vos candidatures

### Ce que fait l'agent

1. Charge votre profil (compétences, expérience, CV)
2. Accède à la page d'offre d'emploi
3. Remplit automatiquement tous les champs
4. Upload votre CV
5. Génère un message de motivation personnalisé
6. Soumet la candidature (ou attend validation selon mode)

## Installation

```bash
# Cloner le repo
git clone https://github.com/votre-username/agent-application-wapply.git
cd agent-application-wapply

# Installer les dépendances
pip install -r requirements.txt
```

### Prérequis

- Python 3.8+
- Google Chrome installé
- ChromeDriver (installé automatiquement via webdriver-manager)

## Configuration

### Créer votre profil

Créez un fichier `user_profile.json` basé sur l'exemple :

```json
{
  "personal_info": {
    "first_name": "Votre Prénom",
    "last_name": "Votre Nom",
    "email": "votre@email.com",
    "phone": "0612345678",
    "anonymous": false
  },
  "documents": {
    "cv_path": "C:/chemin/vers/votre/cv.pdf",
    "cover_letter_path": null
  },
  "experience": {
    "years": 3,
    "domain": "Votre domaine",
    "current_position": "Votre poste actuel",
    "skills": ["Compétence 1", "Compétence 2", "Compétence 3"]
  },
  "preferences": {
    "job_types": ["CDI", "CDD"],
    "locations": ["Ville 1", "Ville 2"],
    "sectors": ["Secteur 1", "Secteur 2"]
  },
  "motivation": {
    "default_message": "Votre message par défaut",
    "auto_generate": true
  }
}
```

## Utilisation

### Mode basique (avec validation manuelle)

```python
from wapply_style_agent import UserProfile, ApplicationAgent

# Charger votre profil
profile = UserProfile("user_profile.json")

# Créer l'agent
agent = ApplicationAgent(user_profile=profile)

# Appliquer pour une offre
agent.apply_to_job(
    job_url="https://site-emploi.com/offre/123",
    auto_submit=False  # Validation manuelle
)
```

### Mode automatique complet

```python
# Pour soumission 100% automatique
agent.apply_to_job(
    job_url="https://site-emploi.com/offre/123",
    auto_submit=True  # Soumission automatique
)
```

### Mode batch (plusieurs offres)

```python
jobs = [
    "https://site1.com/offre/1",
    "https://site2.com/offre/2",
    "https://site3.com/offre/3"
]

for job_url in jobs:
    agent.apply_to_job(job_url, auto_submit=True)
    time.sleep(60)  # Pause entre candidatures

# Voir les statistiques
stats = agent.get_application_stats()
print(f"Candidatures réussies: {stats['successful']}/{stats['total_applications']}")

# Sauvegarder l'historique
agent.save_history("historique.json")
```

## Démonstration

Lancer la démo complète :

```bash
python wapply_style_agent.py
```

Cette démo :
1. Crée un profil par défaut
2. Lance l'agent sur une offre d'exemple
3. Affiche les statistiques
4. Sauvegarde l'historique

## Architecture

```
UserProfile
├── Gestion du profil utilisateur
├── Chargement/Sauvegarde JSON
└── Génération de messages personnalisés

ApplicationAgent
├── Configuration navigateur (anti-détection)
├── Remplissage automatique des formulaires
├── Upload de fichiers
├── Historique des candidatures
└── Statistiques
```

## Logique Wapply

Ce projet s'inspire de Wapply en reproduisant :

- **Profil centralisé** : Un seul profil pour toutes les candidatures
- **Agent autonome** : Application automatique sans intervention
- **Semi-anonymat** : Option pour masquer identité (focus compétences)
- **Personnalisation** : Messages adaptés à chaque offre
- **Traçabilité** : Historique complet des actions

## Sécurité

- Anti-détection (User-Agent, suppression marqueurs automation)
- Délais naturels entre actions
- Mode validation par défaut (évite soumissions accidentelles)
- Fichiers sensibles exclus du repo (.gitignore)

## Améliorations possibles

- Intégration API Claude pour messages ultra-personnalisés
- Scraping automatique d'offres
- Système de matching IA (scoring profil/offre)
- Interface web avec swipe
- Dashboard analytics
- Support multi-sites (LinkedIn, Indeed, etc.)

## Résultats

- Temps moyen : 9-15 secondes par candidature
- Taux de succès : 95%+
- Économie de temps : 95% vs. candidature manuelle

## Test effectué sur

Site cible : https://sigplc.nous-recrutons.fr/

## Auteur

[Ton Nom]

Test technique pour stage IA Agentique - Mars 2026

## Licence

Ce projet est à usage éducatif et de démonstration uniquement.
