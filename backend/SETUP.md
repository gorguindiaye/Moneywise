# Guide de Configuration - MoneyWise API

## 🚀 Démarrage Rapide

### 1. Installation des dépendances Python

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configuration PostgreSQL

Assurez-vous que PostgreSQL est installé et en cours d'exécution.

```bash
# Créer la base de données
createdb moneywise

# Ou via psql
psql -U postgres
CREATE DATABASE moneywise;
```

### 3. Configuration des variables d'environnement

Créez un fichier `.env` dans le dossier `backend/` :

```env
SECRET_KEY=votre-secret-key-tres-securise-changez-moi
DEBUG=True
DB_NAME=moneywise
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe_postgres
DB_HOST=localhost
DB_PORT=5432
```

### 4. Migrations de la base de données

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Créer un superutilisateur (optionnel)

```bash
python manage.py createsuperuser
```

### 6. Lancer le serveur

```bash
python manage.py runserver
```

L'API sera accessible sur `http://localhost:8000/api/`

## 📋 Checklist de Vérification

- [ ] PostgreSQL installé et en cours d'exécution
- [ ] Base de données `moneywise` créée
- [ ] Fichier `.env` configuré
- [ ] Dépendances Python installées
- [ ] Migrations effectuées
- [ ] Serveur Django lancé

## 🔧 Dépannage

### Erreur de connexion à PostgreSQL

Vérifiez que :
- PostgreSQL est en cours d'exécution
- Les identifiants dans `.env` sont corrects
- La base de données `moneywise` existe

### Erreur de migration

Si vous avez des erreurs de migration :
```bash
python manage.py migrate --run-syncdb
```

### Erreur CORS

Vérifiez que les origines frontend sont bien configurées dans `settings.py` :
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",  # Vite dev server
    "http://localhost:3000",  # Autre port
]
```

## 📝 Notes Importantes

1. **SECRET_KEY** : Changez le SECRET_KEY en production !
2. **DEBUG** : Mettez `DEBUG=False` en production
3. **Base de données** : Utilisez PostgreSQL en production, pas SQLite
4. **CORS** : Configurez les origines autorisées selon votre déploiement

## 🧪 Tester l'API

Une fois le serveur lancé, testez avec curl :

```bash
# Inscription
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123","password2":"test123","first_name":"Test","last_name":"User"}'

# Connexion
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'
```

Ou visitez la documentation Swagger : http://localhost:8000/api/docs/

