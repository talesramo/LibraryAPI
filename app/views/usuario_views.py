from rest_framework import viewsets
from app.models.usuario_models import Usuario
from app.schemas.usuario_serializer import UsuarioSerializer
from django_filters.rest_framework import DjangoFilterBackend


class UsuarioViews(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id', 'email']
    http_method_names = ['post','get','patch','delete']


 
