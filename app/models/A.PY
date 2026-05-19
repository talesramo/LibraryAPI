import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LibraryAPI.settings')
django.setup()

from faker import Faker
from validate_docbr import CPF
from app.models.usuario_models import Usuario

fake = Faker('pt_BR')
cpf = CPF()

for i in range(100):

    Usuario.objects.create(
        nome=fake.name(),
        email=fake.unique.email(),
        cpf=cpf.generate(),
        telefone=f"{fake.random_int(11,99)} 9{fake.random_int(1000,9999)}-{fake.random_int(1000,9999)}",
        data_nascimento=fake.date_of_birth(
            minimum_age=18,
            maximum_age=60
        )
    )

print('100 usuários criados!')