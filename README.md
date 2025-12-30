# MoneyWise 💰

Application web moderne de gestion financière personnelle développée avec React et Vite.

## 🚀 Fonctionnalités

- **Authentification sécurisée** : Login et Register avec JWT
- **Tableau de bord** : Visualisation du solde, graphiques (camembert et barres)
- **Gestion des transactions** : CRUD complet avec pagination
- **Catégories personnalisées** : Création et gestion de catégories
- **Export de données** : Export PDF et Excel
- **Thème sombre/clair** : Basculement entre les thèmes
- **Design responsive** : Interface adaptée mobile et desktop

## 🛠️ Stack Technique

- **React.js** (Vite)
- **Tailwind CSS** pour le styling
- **React Router DOM** pour la navigation
- **Axios** pour les appels API
- **Recharts** pour les graphiques
- **Context API** pour l'authentification
- **JWT** pour la gestion de session
- **jsPDF** pour l'export PDF
- **xlsx** pour l'export Excel

## 📦 Installation

1. Installer les dépendances :
```bash
npm install
```

2. Créer un fichier `.env` à la racine du projet :
```env
VITE_API_URL=http://localhost:3000/api
```

3. Lancer le serveur de développement :
```bash
npm run dev
```

4. Build pour la production :
```bash
npm run build
```

## 📁 Structure du projet

```
src/
├── api/              # Services API (axios, auth, transactions, categories)
├── components/       # Composants réutilisables (Sidebar, Layout, PrivateRoute, icons)
├── context/          # Context API (AuthContext)
├── pages/           # Pages de l'application (Login, Register, Dashboard, etc.)
├── hooks/           # Hooks personnalisés (si nécessaire)
├── utils/           # Utilitaires
├── App.jsx          # Composant principal avec routes
└── main.jsx         # Point d'entrée
```

## 🔐 Routes

- `/login` - Page de connexion
- `/register` - Page d'inscription
- `/` - Tableau de bord (protégée)
- `/transactions` - Liste des transactions (protégée)
- `/add` - Ajouter une transaction (protégée)
- `/profile` - Profil utilisateur (protégée)

## 🎨 Design

L'interface est inspirée de Mint et Revolut avec :
- Couleurs : Vert pour les revenus, Rouge pour les dépenses
- Sidebar verticale avec navigation
- Design épuré et moderne
- Support du mode sombre

## 📝 Notes

L'application nécessite un backend API pour fonctionner. Les endpoints attendus sont :

- `POST /api/auth/login`
- `POST /api/auth/register`
- `GET /api/auth/me`
- `GET /api/transactions`
- `POST /api/transactions`
- `PUT /api/transactions/:id`
- `DELETE /api/transactions/:id`
- `GET /api/transactions/stats`
- `GET /api/categories`
- `POST /api/categories`
- `DELETE /api/categories/:id`

## 📄 Licence

MIT
