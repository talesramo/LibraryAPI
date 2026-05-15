from django.contrib import admin
from app.models.usuario_models import Usuario
from app.models.livro_models import Livro


admin.site.register(Usuario)
admin.site.register(Livro)
