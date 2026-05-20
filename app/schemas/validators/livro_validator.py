
def validar_isbn(numero_isbn):
    return len(numero_isbn) == 13 and numero_isbn.isnumeric()