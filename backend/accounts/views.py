from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from .serializers import UserRegistrationSerializer, UserSerializer

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """Vue pour l'inscription d'un nouvel utilisateur."""
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Génération des tokens JWT
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'token': str(refresh.access_token),
            'refresh': str(refresh),
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)


class CustomTokenObtainPairView(TokenObtainPairView):
    """Vue personnalisée pour la connexion qui retourne le format attendu par le frontend."""
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            # Récupérer l'utilisateur depuis l'email
            email = request.data.get('email')
            try:
                user = User.objects.get(email=email)
                response.data['token'] = response.data.pop('access')
                response.data['user'] = UserSerializer(user).data
                # Garder refresh pour le refresh token
                if 'refresh' not in response.data:
                    refresh = RefreshToken.for_user(user)
                    response.data['refresh'] = str(refresh)
            except User.DoesNotExist:
                pass
        
        return response


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    """Retourne les informations de l'utilisateur connecté."""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)

