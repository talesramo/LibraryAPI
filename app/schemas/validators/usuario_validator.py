import re
from validate_docbr import CPF
def validar_cpf (numero_do_cpf):
    cpf = CPF()
    return cpf.validate(numero_do_cpf)

def validar_numero (numero_de_telefone):
    modelo = '[0-9]{2} [0-9]{5}-[0-9]{4}'
    reposta = re.findall(modelo,numero_de_telefone)
    return reposta