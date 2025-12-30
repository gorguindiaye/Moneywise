from django.contrib import admin
from .models import Category, Transaction


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'user__email')
    readonly_fields = ('created_at',)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('type', 'amount', 'category', 'date', 'user', 'created_at')
    list_filter = ('type', 'date', 'created_at')
    search_fields = ('description', 'user__email', 'category__name')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'date'

