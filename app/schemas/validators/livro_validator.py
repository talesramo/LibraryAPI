
def validar_isbn(numero_isbn):
    isbn = numero_isbn.replace("-", "").replace(" ", "")
    return len(isbn) == 13 and isbn.isnumeric()