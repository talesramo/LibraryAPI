from django.db import models
from app.models.livro_models import Livro
from app.models.usuario_models import Usuario
from datetime import date, timedelta

def devolucao():
    return (date.today() + timedelta(30))

class Emprestimo(models.Model):
    usuario= models.ForeignKey(Usuario, on_delete=models.CASCADE)
    livro= models.ForeignKey(Livro, on_delete=models.CASCADE)
    data_emprestimo= models.DateField(auto_now_add=True)
    data_devolucao= models.DateField(default=devolucao, editable=False)
    data_da_devolucao = models.DateField(null=True, blank=True)
    devolvido = models.BooleanField(default=False)
