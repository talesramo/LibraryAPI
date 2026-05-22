from rest_framework import viewsets,status
from app.schemas.emprestimo_serializer import EmprestimoSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from app.models.emprestimo_models import Emprestimo
from app.services.emprestimo_services import realizar_emprestimo
from datetime import date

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

        if date.today() > emprestimo.data_devolucao:
            return Response(
                {'erro': f'O usuário "{emprestimo.usuario.nome}" possui empréstimo em atraso. Regularize antes de deletar.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        if not emprestimo.devolvido:
            return Response(
                {'erro': f'O empréstimo do livro "{emprestimo.livro.titulo}" ainda está ativo. Devolva antes de deletar.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        emprestimo.livro.quantidade_estoque += 1
        emprestimo.livro.save()

        emprestimo.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


    @action(detail=True, methods=['post'], url_path='devolver')
    def devolver(self, request, pk=None):
        emprestimo = self.get_object()

        if emprestimo.devolvido:
            return Response(
                {'erro': 'Este empréstimo já foi devolvido.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        emprestimo.devolvido = True
        emprestimo.data_devolucao_real = date.today()
        emprestimo.livro.quantidade_estoque += 1
        emprestimo.livro.save()
        emprestimo.save()

        serializer = EmprestimoSerializer(emprestimo)
        return Response(serializer.data, status=status.HTTP_200_OK)

    
    @action(detail=False, methods=['get'], url_path='ativos')
    def ativos(self, request):
        emprestimos = Emprestimo.objects.filter(devolvido=False)
        serializer = EmprestimoSerializer(emprestimos, many=True)
        return Response(serializer.data)

    
    @action(detail=False, methods=['get'], url_path='em_atraso')
    def em_atraso(self, request):
        emprestimos = Emprestimo.objects.filter(devolvido=False, data_devolucao__lt=date.today())
        serializer = EmprestimoSerializer(emprestimos, many=True)
        return Response(serializer.data)

    
    @action(detail=False, methods=['get'], url_path='historico')
    def historico(self, request):
        usuario_id = request.query_params.get('usuario_id')
        if not usuario_id:
            return Response(
                {'erro': 'Informe o usuario_id como parâmetro com .'},
                status=status.HTTP_400_BAD_REQUEST
            )
        emprestimos = Emprestimo.objects.filter(usuario__id=usuario_id)
        serializer = EmprestimoSerializer(emprestimos, many=True)
        return Response(serializer.data)
    
    