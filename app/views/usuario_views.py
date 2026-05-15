from rest_framework import viewsets,generics
from app.models.usuario_models import Usuario
from app.schemas.usuario_serializer import UsuarioSerializer

class UsuarioViews(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class ListarUsuario(generics.ListAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

 
