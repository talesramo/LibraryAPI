from app.models.usuario_models import Usuario
from rest_framework import serializers
from .validators.usuario_validator import *

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'
    
    def validate(self,data):
        if not validar_cpf(data['cpf']):
            raise serializers.ValidationError({'CPF':'O CPF informado é inválido. Verifique os números digitados e tente novamente.'})
        elif not validar_numero(data['telefone']):
            raise serializers.ValidationError({'telefone':'O telefone informado é inválido. Use o formato: 34 99999-9999.'})
        return data
    