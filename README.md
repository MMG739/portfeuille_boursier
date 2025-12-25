# Portefeuille boursier

Application web minimale en Flask pour rechercher des informations sur des actions et ETF via l'API Alpha Vantage. L'interface se trouve dans `templates/` et la logique dans `app.py`.

## Prérequis
- Python 3.10+ (Windows)
- Une clé API Alpha Vantage (optionnelle pour démarrer ; le code contient une clé de test mais il est recommandé d'utiliser la vôtre)

## Installation (Windows/PowerShell)
```powershell
# Depuis le dossier du projet
cd "c:\Users\LENOVO\OneDrive - AGILICIS\Bureau\Dev_project\portfeuille_boursier"

# Créer et activer un environnement virtuel
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1

# Installer les dépendances
pip install flask requests
```

## Configuration
- Clé API: modifiez la constante `API_KEY` dans `app.py` avec votre clé Alpha Vantage.
- Variables d'environnement: vous pouvez créer un fichier `.env` (déjà ignoré par Git) si vous préférez ne pas commiter votre clé. Cela nécessiterait d'ajouter `python-dotenv` et de charger les variables (non inclus par défaut).

## Lancer l'application
```powershell
# Depuis l'environnement virtuel activé
python app.py
```
Puis ouvrez http://localhost:8000/ dans votre navigateur.

## Structure
```
app.py
templates/
  base.html
  index.html
```

## Notes
- Les quotas d'Alpha Vantage peuvent limiter le nombre d'appels.
- Le port par défaut est `8000` (modifiable dans `app.py`).
- Les erreurs API sont gérées de manière simple et affichées dans l'interface.
