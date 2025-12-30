from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum, Q, Count
from django.http import HttpResponse
from django.utils import timezone
from datetime import datetime
import csv
from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

from .models import Category, Transaction
from .serializers import (
    CategorySerializer,
    TransactionSerializer,
    TransactionListSerializer
)
from .permissions import IsOwner
from .pagination import TransactionPagination


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet pour la gestion des catégories."""
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, IsOwner]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']
    
    def get_queryset(self):
        """Retourne uniquement les catégories de l'utilisateur connecté."""
        return Category.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """Crée une catégorie en assignant automatiquement l'utilisateur."""
        serializer.save(user=self.request.user)


class TransactionViewSet(viewsets.ModelViewSet):
    """ViewSet pour la gestion des transactions."""
    permission_classes = [IsAuthenticated, IsOwner]
    pagination_class = TransactionPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type', 'category', 'date']
    search_fields = ['description', 'category__name']
    ordering_fields = ['date', 'amount', 'created_at']
    ordering = ['-date', '-created_at']
    
    def get_queryset(self):
        """Retourne uniquement les transactions de l'utilisateur connecté."""
        queryset = Transaction.objects.filter(user=self.request.user)
        
        # Filtres par mois et année
        month = self.request.query_params.get('month', None)
        year = self.request.query_params.get('year', None)
        
        if month:
            queryset = queryset.filter(date__month=month)
        if year:
            queryset = queryset.filter(date__year=year)
        
        return queryset
    
    def get_serializer_class(self):
        """Retourne le serializer approprié selon l'action."""
        if self.action == 'list':
            return TransactionListSerializer
        return TransactionSerializer
    
    def perform_create(self, serializer):
        """Crée une transaction en assignant automatiquement l'utilisateur."""
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Retourne les statistiques des transactions."""
        month = request.query_params.get('month', None)
        year = request.query_params.get('year', None)
        
        queryset = self.get_queryset()
        
        # Calcul du solde
        total_income = queryset.filter(type='INCOME').aggregate(
            total=Sum('amount')
        )['total'] or 0
        
        total_expense = queryset.filter(type='EXPENSE').aggregate(
            total=Sum('amount')
        )['total'] or 0
        
        balance = total_income - total_expense
        
        # Dépenses par catégorie
        expenses_by_category = queryset.filter(type='EXPENSE').values(
            'category__name'
        ).annotate(
            value=Sum('amount')
        ).order_by('-value')
        
        expenses_data = [
            {'name': item['category__name'] or 'Sans catégorie', 'value': float(item['value'])}
            for item in expenses_by_category
        ]
        
        # Données mensuelles (revenus vs dépenses)
        monthly_data = []
        if month and year:
            # Données pour le mois sélectionné
            month_income = queryset.filter(
                type='INCOME',
                date__month=month,
                date__year=year
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            month_expense = queryset.filter(
                type='EXPENSE',
                date__month=month,
                date__year=year
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            month_names = [
                '', 'Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'
            ]
            
            monthly_data.append({
                'month': month_names[int(month)],
                'revenue': float(month_income),
                'expense': float(month_expense)
            })
        else:
            # Données pour les 12 derniers mois
            from datetime import datetime, timedelta
            from django.utils import timezone
            
            end_date = timezone.now().date()
            start_date = end_date - timedelta(days=365)
            
            transactions = queryset.filter(date__gte=start_date, date__lte=end_date)
            
            # Grouper par mois
            monthly_stats = {}
            for transaction in transactions:
                month_key = transaction.date.strftime('%Y-%m')
                if month_key not in monthly_stats:
                    monthly_stats[month_key] = {'revenue': 0, 'expense': 0}
                
                if transaction.type == 'INCOME':
                    monthly_stats[month_key]['revenue'] += float(transaction.amount)
                else:
                    monthly_stats[month_key]['expense'] += float(transaction.amount)
            
            month_names = [
                '', 'Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'
            ]
            
            for month_key in sorted(monthly_stats.keys()):
                year, month = month_key.split('-')
                monthly_data.append({
                    'month': month_names[int(month)],
                    'revenue': monthly_stats[month_key]['revenue'],
                    'expense': monthly_stats[month_key]['expense']
                })
        
        return Response({
            'balance': float(balance),
            'expensesByCategory': expenses_data,
            'monthlyData': monthly_data
        })
    
    @action(detail=False, methods=['get'])
    def balance(self, request):
        """Retourne le solde global de l'utilisateur."""
        queryset = self.get_queryset()
        
        total_income = queryset.filter(type='INCOME').aggregate(
            total=Sum('amount')
        )['total'] or 0
        
        total_expense = queryset.filter(type='EXPENSE').aggregate(
            total=Sum('amount')
        )['total'] or 0
        
        balance = total_income - total_expense
        
        return Response({
            'balance': float(balance),
            'total_income': float(total_income),
            'total_expense': float(total_expense)
        })
    
    @action(detail=False, methods=['get'])
    def export_csv(self, request):
        """Exporte les transactions en CSV."""
        queryset = self.get_queryset()
        
        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = 'attachment; filename="transactions.csv"'
        
        # Ajouter BOM pour Excel
        response.write('\ufeff')
        
        writer = csv.writer(response, delimiter=';')
        writer.writerow(['Type', 'Montant', 'Catégorie', 'Description', 'Date'])
        
        for transaction in queryset:
            writer.writerow([
                transaction.get_type_display(),
                str(transaction.amount),
                transaction.category.name if transaction.category else 'Sans catégorie',
                transaction.description or '',
                transaction.date.strftime('%d/%m/%Y')
            ])
        
        return response
    
    @action(detail=False, methods=['get'])
    def export_pdf(self, request):
        """Exporte les transactions en PDF."""
        month = request.query_params.get('month', None)
        year = request.query_params.get('year', None)
        
        queryset = self.get_queryset()
        
        if month and year:
            queryset = queryset.filter(date__month=month, date__year=year)
            filename = f"transactions_{year}_{month}.pdf"
        else:
            filename = "transactions.pdf"
        
        # Créer le PDF
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#1f2937'),
            spaceAfter=30
        )
        
        # Titre
        title = Paragraph("Mes Transactions", title_style)
        elements.append(title)
        elements.append(Spacer(1, 0.2*inch))
        
        # Données du tableau
        data = [['Type', 'Montant', 'Catégorie', 'Description', 'Date']]
        
        for transaction in queryset[:100]:  # Limiter à 100 transactions
            data.append([
                transaction.get_type_display(),
                f"{transaction.amount}€",
                transaction.category.name if transaction.category else 'Sans catégorie',
                transaction.description or '-',
                transaction.date.strftime('%d/%m/%Y')
            ])
        
        # Créer le tableau
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3b82f6')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
        ]))
        
        elements.append(table)
        
        # Générer le PDF
        doc.build(elements)
        
        response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        
        return response

