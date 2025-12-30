from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Category, Transaction

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    """Serializer pour les catégories."""
    
    class Meta:
        model = Category
        fields = ('id', 'name', 'created_at')
        read_only_fields = ('id', 'created_at')
    
    def validate_name(self, value):
        """Vérifie que le nom de catégorie est unique pour l'utilisateur."""
        user = self.context['request'].user
        if self.instance:
            # Mode édition : vérifier si un autre objet avec le même nom existe
            if Category.objects.filter(user=user, name=value).exclude(pk=self.instance.pk).exists():
                raise serializers.ValidationError("Une catégorie avec ce nom existe déjà.")
        else:
            # Mode création : vérifier si le nom existe déjà
            if Category.objects.filter(user=user, name=value).exists():
                raise serializers.ValidationError("Une catégorie avec ce nom existe déjà.")
        return value


class TransactionSerializer(serializers.ModelSerializer):
    """Serializer pour les transactions."""
    category_name = serializers.SerializerMethodField()
    category = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    
    class Meta:
        model = Transaction
        fields = (
            'id', 'type', 'amount', 'description', 'date',
            'category', 'category_name', 'user', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'user', 'created_at', 'updated_at')
    
    def get_category_name(self, obj):
        """Retourne le nom de la catégorie ou None si elle n'existe pas."""
        return obj.category.name if obj.category else None
    
    def validate_type(self, value):
        """Convertit le type en majuscules si nécessaire."""
        if isinstance(value, str):
            return value.upper()
        return value
    
    def validate_amount(self, value):
        """Valide que le montant est positif."""
        if value <= 0:
            raise serializers.ValidationError("Le montant doit être supérieur à 0.")
        return value
    
    def validate_category(self, value):
        """Valide et récupère la catégorie par nom ou ID."""
        if not value:
            return None
        
        user = self.context['request'].user
        
        # Si c'est un nombre, chercher par ID
        if isinstance(value, (int, str)) and str(value).isdigit():
            try:
                category = Category.objects.get(id=int(value), user=user)
                return category
            except Category.DoesNotExist:
                raise serializers.ValidationError("Cette catégorie n'existe pas ou ne vous appartient pas.")
        
        # Sinon, chercher par nom
        if isinstance(value, str):
            try:
                category = Category.objects.get(name=value, user=user)
                return category
            except Category.DoesNotExist:
                raise serializers.ValidationError(f"La catégorie '{value}' n'existe pas.")
            except Category.MultipleObjectsReturned:
                # Si plusieurs catégories avec le même nom (ne devrait pas arriver)
                category = Category.objects.filter(name=value, user=user).first()
                return category
        
        return value
    
    def create(self, validated_data):
        """Crée une transaction en assignant automatiquement l'utilisateur."""
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
    
    def to_representation(self, instance):
        """Convertit le type en minuscules pour correspondre au frontend."""
        representation = super().to_representation(instance)
        representation['type'] = representation['type'].lower()
        return representation


class TransactionListSerializer(serializers.ModelSerializer):
    """Serializer simplifié pour la liste des transactions."""
    category_name = serializers.SerializerMethodField()
    category = serializers.SerializerMethodField()
    
    class Meta:
        model = Transaction
        fields = (
            'id', 'type', 'amount', 'description', 'date',
            'category', 'category_name', 'created_at'
        )
    
    def get_category_name(self, obj):
        """Retourne le nom de la catégorie ou None si elle n'existe pas."""
        return obj.category.name if obj.category else None
    
    def get_category(self, obj):
        """Retourne le nom de la catégorie pour compatibilité."""
        return obj.category.name if obj.category else None
    
    def to_representation(self, instance):
        """Convertit le type en minuscules pour correspondre au frontend."""
        representation = super().to_representation(instance)
        representation['type'] = representation['type'].lower()
        return representation

