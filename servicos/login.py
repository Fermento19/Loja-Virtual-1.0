import dados.usuarios

def validar_campos(email,senha):
    if not email or not senha:
        return None

    email = email.strip().lower()

    usuario = dados.usuarios.buscar_por_email(email)
    if not usuario:
        return None

    id, nome, email, user_senha = usuario

    if senha == user_senha:
        return {
            "id": id,
            "nome": nome,
            "email": email
        }

    return None