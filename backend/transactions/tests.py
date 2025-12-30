from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from .models import Category, Transaction

User = get_user_model()


class CategoryTestCase(TestCase):
    """Tests pour le modèle Category."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_create_category(self):
        """Test de création d'une catégorie."""
        url = '/api/categories/'
        data = {'name': 'Alimentation'}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 1)
        self.assertEqual(Category.objects.get().name, 'Alimentation')
    
    def test_unique_category_per_user(self):
        """Test que chaque utilisateur peut avoir des catégories uniques."""
        Category.objects.create(user=self.user, name='Alimentation')
        
        url = '/api/categories/'
        data = {'name': 'Alimentation'}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class TransactionTestCase(TestCase):
    """Tests pour le modèle Transaction."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        self.category = Category.objects.create(
            user=self.user,
            name='Alimentation'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_create_income_transaction(self):
        """Test de création d'une transaction de revenu."""
        url = '/api/transactions/'
        data = {
            'type': 'INCOME',
            'amount': '1000.00',
            'description': 'Salaire',
            'date': '2024-01-15',
            'category': self.category.id
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Transaction.objects.count(), 1)
        transaction = Transaction.objects.get()
        self.assertEqual(transaction.type, 'INCOME')
        self.assertEqual(float(transaction.amount), 1000.00)
    
    def test_create_expense_transaction(self):
        """Test de création d'une transaction de dépense."""
        url = '/api/transactions/'
        data = {
            'type': 'EXPENSE',
            'amount': '50.00',
            'description': 'Courses',
            'date': '2024-01-15',
            'category': self.category.id
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        transaction = Transaction.objects.get()
        self.assertEqual(transaction.type, 'EXPENSE')
    
    def test_validate_positive_amount(self):
        """Test que le montant doit être positif."""
        url = '/api/transactions/'
        data = {
            'type': 'EXPENSE',
            'amount': '-10.00',
            'date': '2024-01-15'
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_user_can_only_access_own_transactions(self):
        """Test qu'un utilisateur ne peut accéder qu'à ses propres transactions."""
        other_user = User.objects.create_user(
            email='other@example.com',
            password='testpass123'
        )
        other_transaction = Transaction.objects.create(
            user=other_user,
            type='INCOME',
            amount=500.00,
            date='2024-01-15'
        )
        
        url = f'/api/transactions/{other_transaction.id}/'
        response = self.client.get(url, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class StatsTestCase(TestCase):
    """Tests pour les statistiques."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(
            user=self.user,
            name='Alimentation'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        # Créer des transactions de test
        Transaction.objects.create(
            user=self.user,
            type='INCOME',
            amount=1000.00,
            date='2024-01-15',
            category=self.category
        )
        Transaction.objects.create(
            user=self.user,
            type='EXPENSE',
            amount=200.00,
            date='2024-01-15',
            category=self.category
        )
    
    def test_balance_endpoint(self):
        """Test de l'endpoint de solde."""
        url = '/api/transactions/balance/'
        response = self.client.get(url, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['balance'], 800.00)
    
    def test_stats_endpoint(self):
        """Test de l'endpoint de statistiques."""
        url = '/api/transactions/stats/'
        response = self.client.get(url, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('balance', response.data)
        self.assertIn('expensesByCategory', response.data)
        self.assertIn('monthlyData', response.data)

