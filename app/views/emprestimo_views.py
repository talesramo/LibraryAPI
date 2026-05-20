from rest_framework import viewsets,status
from app.schemas.emprestimo_serializer import EmprestimoSerializer
from rest_framework.response import Response
from app.models.emprestimo_models import Emprestimo
from app.services.emprestimo_services import realizar_emprestimo

class EmprestimoView(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer

    def create(self, request):
        usuario_id = request.data.get('usuario')
        livro_id = request.data.get('livro')

        emprestimo = realizar_emprestimo(usuario_id, livro_id)
        serializer = EmprestimoSerializer(emprestimo)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def destroy(self, request, pk=None):
        emprestimo = self.get_object()

        if emprestimo.data_emprestimo > emprestimo.data_devolucao:
            return Response(
                {'erro': f'O usuário "{emprestimo.usuario.nome}" possui empréstimo em atraso. Regularize antes de deletar.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        emprestimo.livro.quantidade_estoque += 1
        emprestimo.livro.save()

        emprestimo.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
