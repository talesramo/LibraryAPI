from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from app.views.usuario_views import UsuarioViews
from app.views.livro_views import LivroView
from app.views.emprestimo_views import EmprestimoView
from app.views.relatorio_views import RelatorioView

routers = routers.DefaultRouter()
routers.register('usuario', UsuarioViews, basename='usuario')
routers.register('livro', LivroView, basename='livro')
routers.register('emprestimo', EmprestimoView , basename='emprestimo')
routers.register('relatorio', RelatorioView, basename='relatorio')



urlpatterns = [
    path('admin/', admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path('',include(routers.urls)),

    
]
