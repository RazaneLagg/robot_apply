# Robot d'Application pour SIG PLC

Bot d'automatisation de candidatures pour le site de recrutement SIG.

## Installation

```bash
pip install selenium
```

Prérequis:
- Python 3.8+
- Google Chrome installé
- ChromeDriver compatible avec votre version de Chrome

## Configuration rapide

1. Ouvrir `sig_application_bot.py`
2. Modifier la section CONFIGURATION avec vos informations:

```python
config = {
    "job_url": "https://sigplc.nous-recrutons.fr/poste/...",
    "first_name": "Votre prénom",
    "last_name": "Votre nom",
    "email": "votre.email@example.com",
    "phone": "0612345678",
    "cv_path": "/chemin/absolu/vers/cv.pdf",  # IMPORTANT: Chemin complet
    "cover_letter_path": None,
    "message": "Votre message de motivation"
}
```

3. Lancer:

```bash
python sig_application_bot.py
```

## Fonctionnement

Le bot effectue automatiquement:

1. Chargement de la page d'offre
2. Remplissage des champs (prénom, nom, email, téléphone)
3. Upload du CV (et lettre de motivation si fournie)
4. Ajout du message complémentaire
5. Acceptation RGPD
6. Soumission du formulaire (après vérification)

## Mode de soumission

Par défaut, le bot remplit le formulaire mais ne le soumet pas automatiquement.
Cela permet de vérifier les informations avant soumission.

Pour activer la soumission automatique, décommentez ces lignes dans le code:

```python
# Dans la méthode apply(), étape 5:
submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
submit_button.click()
```

## Architecture

```
SIGApplicationBot
├── setup_driver()    # Configuration Chrome avec anti-détection
└── apply()           # Processus complet de candidature
```

Le bot utilise:
- Selenium pour l'automation du navigateur
- Options Chrome pour éviter la détection
- Délais intelligents pour simuler un comportement humain

## Sécurité

- User-Agent réaliste
- Suppression des marqueurs d'automation
- Délais aléatoires entre actions
- Mode headless disponible pour exécution en arrière-plan

## Résolution de problèmes

### "ChromeDriver not found"

Installer ChromeDriver:

Option 1 (automatique):
```bash
pip install webdriver-manager
```

Puis modifier le code:
```python
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
self.driver = webdriver.Chrome(service=service, options=chrome_options)
```

Option 2 (manuel):
Télécharger depuis https://chromedriver.chromium.org/

### "File not found" pour le CV

Utiliser le chemin absolu complet:
```python
import os
cv_path = os.path.abspath("cv.pdf")
```

### Le formulaire ne se remplit pas

Vérifier que les sélecteurs CSS sont toujours valides.
Les sites web changent parfois leur structure HTML.

## Utilisation en production

Pour appliquer sur plusieurs offres:

```python
from sig_application_bot import SIGApplicationBot

bot = SIGApplicationBot(headless=True)

job_urls = [
    "https://sigplc.nous-recrutons.fr/poste/offre1/",
    "https://sigplc.nous-recrutons.fr/poste/offre2/",
]

for url in job_urls:
    success = bot.apply(
        job_url=url,
        first_name="Jean",
        last_name="Dupont",
        email="jean.dupont@email.com",
        phone="0612345678",
        cv_path="/path/to/cv.pdf"
    )
    
    if success:
        print(f"OK: {url}")
    else:
        print(f"ÉCHEC: {url}")
    
    time.sleep(60)  # Pause entre candidatures
```

## Limitations légales

Ce bot est fourni à des fins éducatives et de démonstration.

Considérations:
- Vérifiez les CGU du site avant utilisation
- N'envoyez que des candidatures pertinentes
- Respectez les recruteurs (pas de spam)
- Utilisez de manière responsable

## Améliorations possibles

- Génération automatique de lettres de motivation via LLM
- Base de données pour tracking des candidatures
- Gestion des CAPTCHAs
- Multi-threading pour candidatures en batch
- Dashboard de monitoring

## Structure du projet

```
sig-application-bot/
├── sig_application_bot.py    # Bot principal
├── README.md                  # Cette documentation
└── requirements.txt           # Dépendances Python
```

## Contact

Pour questions ou améliorations, contactez [votre email].

## Licence

Usage éducatif uniquement.
