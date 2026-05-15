from rest_framework import viewsets, generics
from app.schemas.livro_serializer import LivroSerializer
from app.models.livro_models import Livro

class LivroView(viewsets.ModelViewSet):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer

class ListarLivros(generics.ListAPIView):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer