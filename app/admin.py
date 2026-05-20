from django.contrib import admin
from app.models.usuario_models import Usuario
from app.models.livro_models import Livro
from app.models.emprestimo_models import Emprestimo


admin.site.register(Usuario)
admin.site.register(Livro)
admin.site.register(Emprestimo)