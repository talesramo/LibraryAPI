from django.db.models import Count
from django.db.models.functions import TruncMonth
from rest_framework.viewsets import ViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from datetime import date

from app.models import Emprestimo



class RelatorioView(ViewSet):
    
    def list(self, request):

        top_livros = (Emprestimo.objects.values('livro__titulo', 'livro__autor').annotate(total=Count('livro')).order_by('-total')[:5])

        usuarios_atrasados = (Emprestimo.objects.filter(devolvido=False, data_devolucao__lt=date.today()).values('usuario__nome', 'usuario__email', 'livro__titulo', 'data_devolucao'))

        emprestimos_por_mes = (Emprestimo.objects.annotate(mes=TruncMonth('data_emprestimo')).values('mes').annotate(total=Count('id')).order_by('-mes')[:6])

        return Response({
            'top_livros': list(top_livros),
            'usuarios_atrasados': list(usuarios_atrasados),
            'emprestimos_por_mes': list(emprestimos_por_mes),
        })