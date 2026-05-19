from django.db import models

class Livro(models.Model):

    CATEGORIA = (
        ('##','Não Identificado'),
        ('Ro','Romance'),
        ('Po', 'Poesia'),
        ('Te','Teatro'),
        ('Fi','Ficção'),
        ('Ci','Científica'),
        ('Fa','Fantasia'),
        ('Su','Suspense'),
        ('Bi','Biografia'),

    )

    titulo = models.CharField(max_length=80, blank=False, null=False,unique=True)
    autor = models.CharField(max_length=100, blank=False, null=False)
    isbn = models.CharField(max_length=13, blank=False, null=False, unique= True)
    categoria = models.CharField(max_length=2, choices=CATEGORIA, default='##')
    ano_publicacao = models.DateField(blank=False, null=False)
    quantidade_estoque = models.CharField(max_length=3, blank=False, null=False)

    def __str__(self):
        return self.isbn