def senha_forte(senha: str) -> bool:
    """
    Verifica se uma senha atende aos critérios mínimos de segurança. Regras:
    - Deve ter pelo menos 8 caracteres
    - Deve conter pelo menos uma letra maiúscula
    - Deve conter pelo menos uma letra minúscula
    - Deve conter pelo menos um número
    """
    if len(senha) < 8:
        return False
    
    tem_maiuscula = False
    tem_minuscula = False
    tem_numero = False
    
    for char in senha:
        if char.isupper():
            tem_maiuscula = True
        elif char.islower():
            tem_minuscula = True
        elif char.isdigit():
            tem_numero = True
            
    return tem_maiuscula and tem_minuscula and tem_numero
