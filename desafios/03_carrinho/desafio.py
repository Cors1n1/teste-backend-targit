def calcular_total_carrinho(carrinho: list) -> float:
    """
    Receba uma lista de itens (dicionários com 'preco' e 'quantidade')
    e retorne o valor total da compra. Carrinho vazio deve retornar 0.0.
    """
    total = 0.0
    for item in carrinho:
        total += item["preco"] * item["quantidade"]
    return total
