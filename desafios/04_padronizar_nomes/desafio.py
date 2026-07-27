def padronizar_nomes(nomes: list) -> list:
    """
    Receba uma lista de nomes "sujos" (espaços extras, maiúsculas/minúsculas misturadas)
    e retorne-os formatados corretamente:
    - sem espaços nas extremidades
    - com a capitalização adequada de nomes próprios.
    """
    return [nome.strip().title() for nome in nomes]
