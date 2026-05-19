from rest_framework import viewsets,generics
from app.models.usuario_models import Usuario
from app.schemas.usuario_serializer import UsuarioSerializer
from django_filters.rest_framework import DjangoFilterBackend


class UsuarioViews(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id', 'email']

class ListarUsuario(generics.ListAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

 
