from app.models.livro_models import Livro
from rest_framework import serializers
from .validators.livro_validator import * 

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = '__all__'
    
    def validate(self,data):

        if not validar_autor(data['autor']):
            raise serializers.ValidationError({'Nome do autor': 'O nome do autor informado é inválido.'})

        if not valdiar_isbn(data['isbn']):
            raise serializers.ValidationError({'ISBN':'O ISBN informado é inválido. Verifique os dados e tente novamente'})
        
        if not validar_estoque(data['quantidade_estoque']):
            raise serializers.ValidationError({'Estoque': 'A quantidade em estoque deve estar entre 0 e 999.'})

        return data