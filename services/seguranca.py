import hashlib

def gerar_hash(senha):
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()
