

def validar_autor(nome_do_autor):
    return nome_do_autor.isalpha()

def valdiar_isbn(numero_isbn):
    return len(numero_isbn) == 13 and numero_isbn.isnumeric()

def validar_estoque(quantidade_no_estoque):
    return len(quantidade_no_estoque) <= 3 and quantidade_no_estoque.isnumeric()