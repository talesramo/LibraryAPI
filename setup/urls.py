from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from app.views.usuario_views import UsuarioViews,ListarUsuario
from app.views.livro_views import LivroView, ListarLivros
from app.views.emprestimo_views import EmprestimoView

routers = routers.DefaultRouter()
routers.register('usuario', UsuarioViews, basename='usuario')
routers.register('livro', LivroView, basename='livro')
routers.register('emprestimo', EmprestimoView , basename='emprestimo')

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path('',include(routers.urls)),
    path('listarlivro/', ListarLivros.as_view(), name='listar_livro'),
    path('listar_usuario/', ListarUsuario.as_view(), name='listar_usuario'),
]
