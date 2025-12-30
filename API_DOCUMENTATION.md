# Documentation API Backend

Cette application frontend nécessite un backend API avec les endpoints suivants :

## Authentification

### POST /api/auth/login
**Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "token": "jwt_token_here",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "user@example.com"
  }
}
```

### POST /api/auth/register
**Body:**
```json
{
  "name": "John Doe",
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "token": "jwt_token_here",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "user@example.com"
  }
}
```

### GET /api/auth/me
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Response:**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "user@example.com"
}
```

## Transactions

### GET /api/transactions?page=1&limit=10
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Response:**
```json
{
  "transactions": [
    {
      "id": 1,
      "type": "income",
      "amount": 1000.00,
      "category": "Salaire",
      "description": "Salaire mensuel",
      "date": "2024-01-15T00:00:00.000Z"
    }
  ],
  "totalPages": 5,
  "currentPage": 1
}
```

### POST /api/transactions
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Body:**
```json
{
  "type": "expense",
  "amount": 50.00,
  "category": "Alimentation",
  "description": "Courses",
  "date": "2024-01-15"
}
```

**Response:**
```json
{
  "id": 2,
  "type": "expense",
  "amount": 50.00,
  "category": "Alimentation",
  "description": "Courses",
  "date": "2024-01-15T00:00:00.000Z"
}
```

### PUT /api/transactions/:id
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Body:**
```json
{
  "type": "expense",
  "amount": 60.00,
  "category": "Alimentation",
  "description": "Courses",
  "date": "2024-01-15"
}
```

### DELETE /api/transactions/:id
**Headers:**
```
Authorization: Bearer jwt_token_here
```

### GET /api/transactions/stats?month=1&year=2024
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Response:**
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

## Catégories

### GET /api/categories
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Alimentation"
  },
  {
    "id": 2,
    "name": "Transport"
  }
]
```

### POST /api/categories
**Headers:**
```
Authorization: Bearer jwt_token_here
```

**Body:**
```json
{
  "name": "Loisirs"
}
```

**Response:**
```json
{
  "id": 3,
  "name": "Loisirs"
}
```

### DELETE /api/categories/:id
**Headers:**
```
Authorization: Bearer jwt_token_here
```

## Codes d'erreur

- `401` : Non autorisé (token invalide ou expiré)
- `400` : Requête invalide
- `404` : Ressource non trouvée
- `500` : Erreur serveur

