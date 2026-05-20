from rest_framework import viewsets
from app.models.usuario_models import Usuario
from app.schemas.usuario_serializer import UsuarioSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework.decorators import action


class UsuarioViews(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id', 'email']
    http_method_names = ['post','get','patch','delete']

    @action(detail=False, methods=['get'], url_path='ativos')
    def livros(self, request):
        livros = Usuario.objects.all()
        serializer = UsuarioSerializer(livros,many=True)

        return Response(serializer.data)


 
