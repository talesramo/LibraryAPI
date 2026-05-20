from rest_framework import viewsets
from app.schemas.livro_serializer import LivroSerializer
from app.models.livro_models import Livro
from rest_framework.decorators import action
from rest_framework.response import Response

from django_filters.rest_framework import DjangoFilterBackend

class LivroView(viewsets.ModelViewSet):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id', 'isbn']
    http_method_names = ['post','get','patch','delete']

    @action(detail=False, methods=['get'], url_path='ativos')
    def livros(self, request):
        livros = Livro.objects.all()
        serializer = LivroSerializer(livros,many=True)
        return Response(serializer.data)