from dados.usuarios import inserir, buscar_por_email
import re

def validar_email(email):
    padrao = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"

    return re.match(padrao, email) is not None

def validar_senha(senha):
    if len(senha) < 8:
        return False

    if not any(letra.isalpha() for letra in senha):
        return False

    if not any(caractere.isdigit() for caractere in senha):
        return False

    return True

def cadastrar(nome,email,senha):
    nome = nome.strip()
    email = email.strip().lower()
    senha = senha.strip()

    if not nome or not email or not senha:
        return False, "Preencha todos os campos."

    if not validar_senha(senha):
        return False, "A senha precisa ter:\n8 caracteres\n1 letra \n1 número."

    if not validar_email(email):
        return False, "Formato de e-mail inválido."

    if buscar_por_email(email):
        return False, "Este e-mail já está cadastrado."

    inserir(nome, email, senha)

    return True, "Cadastro realizado com sucesso!"