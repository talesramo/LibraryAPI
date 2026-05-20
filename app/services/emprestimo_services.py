from app.models.emprestimo_models import Emprestimo
from app.models.livro_models import Livro
from app.models.usuario_models import Usuario
from rest_framework.exceptions import ValidationError

def realizar_emprestimo(usuario_id, livro_id):

    try:
        usuario = Usuario.objects.get(id=usuario_id)
        livro = Livro.objects.get(id=livro_id)
    except Usuario.DoesNotExist:
        raise ValidationError({'usuario': 'Verifique se o Usuario existe.'})
    
    try:
        livro = Livro.objects.get(id=livro_id)
    except Livro.DoesNotExist:
        raise ValidationError({'livro': 'Verifique se o Livro existe.'})
    
    existe_emprestimo = Emprestimo.objects.filter(usuario=usuario, livro=livro).exists()
    if existe_emprestimo:
        raise ValidationError({'emprestimo': f'O livro {livro.titulo} está com o emprstimo ativo'})

    if int(livro.quantidade_estoque) <= 0:
        raise ValidationError({'livro': f'O livro "{livro.titulo}" não está disponível no estoque.'})

    livro.quantidade_estoque = int(livro.quantidade_estoque) -1
    livro.save()

    emprestimo = Emprestimo.objects.create(
        usuario=usuario,
        livro=livro,
    )

    return emprestimo