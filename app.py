# Login de laboratorio com consulta parametrizada e senha derivada com salt.
import getpass
import hashlib
import hmac
import os
import sqlite3
import sys

ITERACOES_PBKDF2 = 600_000

conn = sqlite3.connect(":memory:")
conn.execute(
    """
    CREATE TABLE usuarios (
        usuario TEXT PRIMARY KEY,
        salt BLOB NOT NULL,
        senha_hash BLOB NOT NULL
    )
    """
)


def derivar_senha(senha, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        ITERACOES_PBKDF2,
    )


def criar_usuario(usuario, senha):
    if not usuario:
        raise ValueError("O usuário não pode ser vazio.")
    if len(senha) < 12:
        raise ValueError("Use uma senha com pelo menos 12 caracteres.")

    salt = os.urandom(16)
    senha_hash = derivar_senha(senha, salt)
    conn.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        (usuario, salt, senha_hash),
    )
    conn.commit()


def login(usuario, senha):
    registro = conn.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    if registro is None:
        return False

    salt, senha_hash_armazenada = registro
    senha_hash_informada = derivar_senha(senha, salt)
    return hmac.compare_digest(senha_hash_informada, senha_hash_armazenada)


def main():
    # Configure essas variáveis fora do código; não reutilize credenciais reais.
    usuario_admin = os.environ.get("APP_ADMIN_USER")
    senha_admin = os.environ.get("APP_ADMIN_PASSWORD")
    if not usuario_admin or not senha_admin:
        print(
            "Configure APP_ADMIN_USER e APP_ADMIN_PASSWORD para iniciar o laboratório.",
            file=sys.stderr,
        )
        return 2

    try:
        criar_usuario(usuario_admin, senha_admin)
    except ValueError as erro:
        print(f"Configuração inválida: {erro}", file=sys.stderr)
        return 2

    try:
        usuario = input("Usuário: ")
        senha = getpass.getpass("Senha: ")
        if login(usuario, senha):
            print("Login realizado com sucesso!")
        else:
            print("Usuário ou senha inválidos.")
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
