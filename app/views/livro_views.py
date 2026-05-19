from rest_framework import viewsets, generics
from app.schemas.livro_serializer import LivroSerializer
from app.models.livro_models import Livro
from django_filters.rest_framework import DjangoFilterBackend

class LivroView(viewsets.ModelViewSet):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id', 'isbn']

class ListarLivros(generics.ListAPIView):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer