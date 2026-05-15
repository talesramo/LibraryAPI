from rest_framework import viewsets
from app.schemas.emprestimo_serializer import EmprestimoSerializer
from app.models.emprestimo_models import Emprestimo

class EmprestimoView(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer
