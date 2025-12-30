# MoneyWise API - Backend Django REST Framework

API REST complète pour l'application de gestion financière MoneyWise.

## 🚀 Installation

### Prérequis

- Python 3.10+
- PostgreSQL 12+
- pip et virtualenv

### Configuration

1. Créer un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

3. Configurer la base de données PostgreSQL :
```bash
# Créer une base de données
createdb moneywise
```

4. Créer un fichier `.env` à la racine du projet backend :
```env
SECRET_KEY=votre-secret-key-super-securise
DEBUG=True
DB_NAME=moneywise
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

5. Effectuer les migrations :
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Créer un superutilisateur (optionnel) :
```bash
python manage.py createsuperuser
```

7. Lancer le serveur de développement :
```bash
python manage.py runserver
```

L'API sera accessible sur `http://localhost:8000/api/`

## 📚 Documentation API

Une fois le serveur lancé, la documentation Swagger est disponible sur :
- **Swagger UI** : http://localhost:8000/api/docs/
- **Schema JSON** : http://localhost:8000/api/schema/

## 🔐 Authentification

L'API utilise JWT (JSON Web Tokens) pour l'authentification.

### Inscription
```bash
POST /api/auth/register/
```

### Connexion
```bash
POST /api/auth/login/
```

### Refresh Token
```bash
POST /api/auth/refresh/
```

### Utilisateur actuel
```bash
GET /api/auth/me/
Headers: Authorization: Bearer <token>
```

## 📊 Endpoints Principaux

### Transactions
- `GET /api/transactions/` - Liste des transactions (paginée)
- `POST /api/transactions/` - Créer une transaction
- `GET /api/transactions/{id}/` - Détails d'une transaction
- `PUT /api/transactions/{id}/` - Modifier une transaction
- `DELETE /api/transactions/{id}/` - Supprimer une transaction
- `GET /api/transactions/stats/` - Statistiques (solde, graphiques)
- `GET /api/transactions/balance/` - Solde global
- `GET /api/transactions/export_csv/` - Export CSV
- `GET /api/transactions/export_pdf/` - Export PDF

### Catégories
- `GET /api/categories/` - Liste des catégories
- `POST /api/categories/` - Créer une catégorie
- `GET /api/categories/{id}/` - Détails d'une catégorie
- `PUT /api/categories/{id}/` - Modifier une catégorie
- `DELETE /api/categories/{id}/` - Supprimer une catégorie

## 🔍 Filtres et Recherche

### Transactions
- `?type=INCOME` ou `?type=EXPENSE` - Filtrer par type
- `?month=1&year=2024` - Filtrer par mois et année
- `?category=1` - Filtrer par catégorie
- `?search=description` - Rechercher dans la description
- `?ordering=-date` - Trier par date (décroissant)

### Catégories
- `?search=nom` - Rechercher par nom
- `?ordering=name` - Trier par nom

## 🧪 Tests

Lancer les tests unitaires :
```bash
python manage.py test
```

## 📦 Structure du Projet

```
backend/
├── accounts/          # Application d'authentification
│   ├── models.py      # Modèle User personnalisé
│   ├── serializers.py # Serializers pour l'auth
│   ├── views.py       # Vues d'authentification
│   └── urls.py        # URLs d'authentification
├── transactions/      # Application principale
│   ├── models.py      # Modèles Category et Transaction
│   ├── serializers.py # Serializers DRF
│   ├── views.py       # ViewSets et endpoints
│   ├── permissions.py # Permissions personnalisées
│   └── tests.py       # Tests unitaires
├── moneywise_api/     # Configuration du projet
│   ├── settings.py    # Configuration Django
│   └── urls.py        # URLs principales
└── manage.py          # Script de gestion Django
```

## 🔒 Sécurité

- **JWT Authentication** : Tous les endpoints (sauf auth) nécessitent un token JWT
- **Permissions IsOwner** : Chaque utilisateur ne peut accéder qu'à ses propres données
- **Validation des données** : Validation stricte des montants et catégories
- **CORS** : Configuration pour autoriser uniquement les origines frontend

## 🛠️ Technologies

- **Django 5.0** : Framework web Python
- **Django REST Framework** : Framework pour APIs REST
- **PostgreSQL** : Base de données relationnelle
- **SimpleJWT** : Authentification JWT
- **django-filter** : Filtrage avancé
- **CORS Headers** : Gestion CORS
- **DRF Spectacular** : Documentation API (Swagger)

## 📝 Notes

- Les montants sont stockés en `Decimal` pour éviter les erreurs de précision
- Les catégories sont uniques par utilisateur
- Les transactions sont automatiquement associées à l'utilisateur connecté
- Le solde est calculé dynamiquement (revenus - dépenses)

