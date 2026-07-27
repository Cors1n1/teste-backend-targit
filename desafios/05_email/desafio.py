def email_valido(email: str) -> bool:
    """
    Sem expressões regulares. Regras:
    - Não pode conter espaços
    - Deve ter exatamente um `@`
    - Deve ter pelo menos um `.`
    Retorna True ou False.
    """
    if " " in email:
        return False
    if email.count("@") != 1:
        return False
    if "." not in email:
        return False
    return True
