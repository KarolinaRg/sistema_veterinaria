# ==========================================
# VALIDACIONES DEL SISTEMA
# ==========================================


# ==========================================
# VALIDAR TEXTO
# ==========================================

def validar_texto(texto):

    """
    Valida que el texto no esté vacío
    """

    return texto.strip() != ""


# ==========================================
# VALIDAR TELÉFONO
# ==========================================

def validar_telefono(telefono):

    """
    Valida que el teléfono tenga
    únicamente números
    """

    return telefono.isdigit()