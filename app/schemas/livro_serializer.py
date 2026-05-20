from app.models.livro_models import Livro
from rest_framework import serializers
from .validators.livro_validator import * 

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = '__all__'
    
    def validate(self,data):

        if not valdiar_isbn(data['isbn']):
            raise serializers.ValidationError({'ISBN':'O ISBN informado é inválido. Verifique os dados e tente novamente'})

        return data