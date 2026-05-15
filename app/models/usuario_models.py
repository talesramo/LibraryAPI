from django.db import models

class Usuario(models.Model):

    nome = models.CharField(max_length=100, blank= False, null=False)
    email = models.CharField(max_length=120, blank= False, null=False)
    cpf = models.CharField(max_length=11, blank= False, null=False)
    telefone = models.CharField(max_length=11, blank= False, null=False)
    data_nascimento = models.DateField(blank=False, null= False)
    
    def __str__(self):
        return self.nome