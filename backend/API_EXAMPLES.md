# Exemples de Requêtes API

Ce document contient des exemples de requêtes pour tester l'API MoneyWise.

## 🔐 Authentification

### 1. Inscription

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "password2": "password123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

**Réponse :**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "name": "John Doe",
    "date_joined": "2024-01-15T10:00:00Z"
  }
}
```

### 2. Connexion

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

**Réponse :**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Obtenir l'utilisateur actuel

```bash
curl -X GET http://localhost:8000/api/auth/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Rafraîchir le token

```bash
curl -X POST http://localhost:8000/api/auth/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "YOUR_REFRESH_TOKEN"
  }'
```

## 📊 Transactions

### 1. Créer une transaction (Revenu)

```bash
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "INCOME",
    "amount": "1000.00",
    "description": "Salaire mensuel",
    "date": "2024-01-15",
    "category": 1
  }'
```

### 2. Créer une transaction (Dépense)

```bash
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "EXPENSE",
    "amount": "50.00",
    "description": "Courses alimentaires",
    "date": "2024-01-15",
    "category": 2
  }'
```

### 3. Lister les transactions

```bash
curl -X GET http://localhost:8000/api/transactions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Avec pagination :**
```bash
curl -X GET "http://localhost:8000/api/transactions/?page=1" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Avec filtres :**
```bash
# Filtrer par type
curl -X GET "http://localhost:8000/api/transactions/?type=EXPENSE" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filtrer par mois et année
curl -X GET "http://localhost:8000/api/transactions/?month=1&year=2024" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Rechercher dans la description
curl -X GET "http://localhost:8000/api/transactions/?search=courses" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Obtenir une transaction spécifique

```bash
curl -X GET http://localhost:8000/api/transactions/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Modifier une transaction

```bash
curl -X PUT http://localhost:8000/api/transactions/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "EXPENSE",
    "amount": "60.00",
    "description": "Courses alimentaires mises à jour",
    "date": "2024-01-15",
    "category": 2
  }'
```

### 6. Supprimer une transaction

```bash
curl -X DELETE http://localhost:8000/api/transactions/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 7. Obtenir les statistiques

```bash
# Statistiques générales
curl -X GET http://localhost:8000/api/transactions/stats/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Statistiques pour un mois spécifique
curl -X GET "http://localhost:8000/api/transactions/stats/?month=1&year=2024" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Réponse :**
```json
{
  "balance": 950.00,
  "expensesByCategory": [
    {
      "name": "Alimentation",
      "value": 200.00
    },
    {
      "name": "Transport",
      "value": 150.00
    }
  ],
  "monthlyData": [
    {
      "month": "Janvier",
      "revenue": 1000.00,
      "expense": 350.00
    }
  ]
}
```

### 8. Obtenir le solde global

```bash
curl -X GET http://localhost:8000/api/transactions/balance/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Réponse :**
```json
{
  "balance": 950.00,
  "total_income": 1000.00,
  "total_expense": 50.00
}
```

### 9. Export CSV

```bash
curl -X GET http://localhost:8000/api/transactions/export_csv/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -o transactions.csv
```

### 10. Export PDF

```bash
# Export PDF général
curl -X GET http://localhost:8000/api/transactions/export_pdf/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -o transactions.pdf

# Export PDF pour un mois spécifique
curl -X GET "http://localhost:8000/api/transactions/export_pdf/?month=1&year=2024" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -o transactions_janvier_2024.pdf
```

## 🏷️ Catégories

### 1. Créer une catégorie

```bash
curl -X POST http://localhost:8000/api/categories/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alimentation"
  }'
```

### 2. Lister les catégories

```bash
curl -X GET http://localhost:8000/api/categories/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Réponse :**
```json
[
  {
    "id": 1,
    "name": "Alimentation",
    "created_at": "2024-01-15T10:00:00Z"
  },
  {
    "id": 2,
    "name": "Transport",
    "created_at": "2024-01-15T10:05:00Z"
  }
]
```

### 3. Obtenir une catégorie spécifique

```bash
curl -X GET http://localhost:8000/api/categories/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Modifier une catégorie

```bash
curl -X PUT http://localhost:8000/api/categories/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alimentation et Restaurants"
  }'
```

### 5. Supprimer une catégorie

```bash
curl -X DELETE http://localhost:8000/api/categories/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 📝 Exemples avec Python (requests)

```python
import requests

BASE_URL = "http://localhost:8000/api"
EMAIL = "user@example.com"
PASSWORD = "password123"

# 1. Inscription
response = requests.post(f"{BASE_URL}/auth/register/", json={
    "email": EMAIL,
    "password": PASSWORD,
    "password2": PASSWORD,
    "first_name": "John",
    "last_name": "Doe"
})
token = response.json()["token"]

# 2. Créer une catégorie
headers = {"Authorization": f"Bearer {token}"}
response = requests.post(f"{BASE_URL}/categories/", json={
    "name": "Alimentation"
}, headers=headers)
category_id = response.json()["id"]

# 3. Créer une transaction
response = requests.post(f"{BASE_URL}/transactions/", json={
    "type": "INCOME",
    "amount": "1000.00",
    "description": "Salaire",
    "date": "2024-01-15",
    "category": category_id
}, headers=headers)

# 4. Obtenir les statistiques
response = requests.get(f"{BASE_URL}/transactions/stats/", headers=headers)
stats = response.json()
print(f"Solde: {stats['balance']}€")
```

## 📝 Exemples avec JavaScript (fetch)

```javascript
const BASE_URL = "http://localhost:8000/api";
let token = "";

// 1. Inscription
async function register() {
  const response = await fetch(`${BASE_URL}/auth/register/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      email: "user@example.com",
      password: "password123",
      password2: "password123",
      first_name: "John",
      last_name: "Doe"
    })
  });
  const data = await response.json();
  token = data.token;
  return data;
}

// 2. Créer une transaction
async function createTransaction() {
  const response = await fetch(`${BASE_URL}/transactions/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${token}`
    },
    body: JSON.stringify({
      type: "INCOME",
      amount: "1000.00",
      description: "Salaire",
      date: "2024-01-15",
      category: 1
    })
  });
  return await response.json();
}

// 3. Obtenir les statistiques
async function getStats() {
  const response = await fetch(`${BASE_URL}/transactions/stats/`, {
    headers: {
      "Authorization": `Bearer ${token}`
    }
  });
  return await response.json();
}
```

