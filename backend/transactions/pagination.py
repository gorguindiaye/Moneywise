from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class TransactionPagination(PageNumberPagination):
    """Pagination personnalisée pour les transactions."""
    page_size = 10
    page_size_query_param = 'limit'
    max_page_size = 100
    
    def get_paginated_response(self, data):
        """Retourne une réponse paginée au format attendu par le frontend."""
        return Response({
            'transactions': data,
            'totalPages': self.page.paginator.num_pages,
            'currentPage': self.page.number,
            'count': self.page.paginator.count,
        })

