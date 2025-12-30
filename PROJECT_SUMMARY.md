# MoneyWise - Résumé du Projet

Application complète de gestion financière personnelle avec frontend React et backend Django REST Framework.

## 📁 Structure du Projet

```
moneywise/
├── backend/                 # API Django REST Framework
│   ├── accounts/           # Application d'authentification
│   ├── transactions/       # Application principale (transactions, catégories)
│   ├── moneywise_api/      # Configuration du projet Django
│   ├── requirements.txt    # Dépendances Python
│   └── manage.py          # Script de gestion Django
│
└── src/                    # Frontend React
    ├── api/               # Services API (Axios)
    ├── components/        # Composants réutilisables
    ├── context/           # Context API (Auth)
    ├── pages/             # Pages de l'application
    └── utils/             # Utilitaires
```

## 🚀 Démarrage Rapide

### Backend (Django)

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configurer .env avec vos paramètres PostgreSQL
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### Frontend (React)

```bash
# Depuis la racine du projet
npm install
npm run dev
```

## 🔑 Fonctionnalités Principales

### Backend API

✅ **Authentification JWT**
- Inscription avec validation
- Connexion avec tokens
- Refresh token
- Endpoint utilisateur actuel

✅ **Transactions**
- CRUD complet
- Filtres par type, catégorie, mois, année
- Recherche dans la description
- Pagination personnalisée
- Calcul automatique du solde

✅ **Catégories**
- CRUD avec unicité par utilisateur
- Validation des noms

✅ **Dashboard & Statistiques**
- Endpoint solde global
- Dépenses par catégorie
- Évolution mensuelle revenus/dépenses
- Filtres par mois et année

✅ **Export**
- Export CSV
- Export PDF mensuel

✅ **Sécurité**
- Permissions IsOwner (accès restreint aux données utilisateur)
- Validation des montants
- Protection JWT sur tous les endpoints

### Frontend React

✅ **Authentification**
- Pages Login et Register
- Stockage JWT (localStorage)
- Routes protégées
- Déconnexion sécurisée

✅ **Tableau de bord**
- Affichage du solde
- Graphique camembert (dépenses par catégorie)
- Graphique barres (revenus vs dépenses)
- Filtres par mois et année

✅ **Transactions**
- Liste paginée
- Modification et suppression
- Édition inline

✅ **Ajout de transaction**
- Formulaire validé
- Sélection de catégorie

✅ **Profil**
- Gestion des catégories
- Export PDF/Excel
- Thème clair/sombre

## 📊 Modèles de Données

### User (Custom)
- Email comme identifiant principal
- Prénom, nom
- Dates de création/modification

### Category
- Nom (unique par utilisateur)
- Utilisateur (ForeignKey)
- Date de création

### Transaction
- Type (INCOME/EXPENSE)
- Montant (Decimal)
- Description
- Date
- Catégorie (ForeignKey, nullable)
- Utilisateur (ForeignKey)
- Dates de création/modification

## 🔌 Endpoints API

### Authentification
- `POST /api/auth/register/` - Inscription
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/refresh/` - Refresh token
- `GET /api/auth/me/` - Utilisateur actuel

### Transactions
- `GET /api/transactions/` - Liste (paginée)
- `POST /api/transactions/` - Créer
- `GET /api/transactions/{id}/` - Détails
- `PUT /api/transactions/{id}/` - Modifier
- `DELETE /api/transactions/{id}/` - Supprimer
- `GET /api/transactions/stats/` - Statistiques
- `GET /api/transactions/balance/` - Solde
- `GET /api/transactions/export_csv/` - Export CSV
- `GET /api/transactions/export_pdf/` - Export PDF

### Catégories
- `GET /api/categories/` - Liste
- `POST /api/categories/` - Créer
- `GET /api/categories/{id}/` - Détails
- `PUT /api/categories/{id}/` - Modifier
- `DELETE /api/categories/{id}/` - Supprimer

## 🛠️ Technologies Utilisées

### Backend
- Django 5.0
- Django REST Framework
- PostgreSQL
- SimpleJWT
- django-filter
- CORS Headers
- DRF Spectacular (Swagger)
- ReportLab (PDF)

### Frontend
- React 19
- Vite
- Tailwind CSS
- React Router DOM
- Axios
- Recharts
- Context API
- jsPDF
- xlsx

## 📝 Documentation

- `backend/README.md` - Documentation backend complète
- `backend/API_EXAMPLES.md` - Exemples de requêtes API
- `backend/SETUP.md` - Guide de configuration
- `README.md` - Documentation frontend
- `API_DOCUMENTATION.md` - Documentation API (format attendu)

## 🔒 Sécurité

- Authentification JWT sur tous les endpoints protégés
- Permissions IsOwner pour l'isolation des données
- Validation stricte des données
- CORS configuré pour les origines frontend
- Validation des montants (positifs uniquement)
- Catégories uniques par utilisateur

## 🧪 Tests

Tests unitaires inclus pour :
- Création de catégories
- Création de transactions
- Validation des montants
- Isolation des données utilisateur
- Endpoints de statistiques

```bash
python manage.py test
```

## 📦 Déploiement

### Backend
1. Configurer les variables d'environnement
2. Mettre `DEBUG=False` en production
3. Configurer un serveur WSGI (Gunicorn + Nginx)
4. Configurer PostgreSQL en production

### Frontend
1. Build : `npm run build`
2. Servir les fichiers statiques avec Nginx ou un CDN
3. Configurer l'URL de l'API dans `.env`

## 🎯 Prochaines Étapes (Optionnel)

- [ ] Ajout de tests E2E
- [ ] Mise en cache des statistiques
- [ ] Notifications par email
- [ ] Support multi-devises
- [ ] Budgets et alertes
- [ ] Import de transactions (CSV, Excel)
- [ ] Graphiques avancés
- [ ] Application mobile (React Native)

## 📄 Licence

MIT

