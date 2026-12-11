"""Valida o antes e o depois. Rode: python teste_login.py"""
import importlib

CASOS = [
    ("admin", "S3nh@Forte!", True, "login legítimo"),
    ("admin", "senha errada", False, "senha errada"),
    ("admin' --", "qualquer", False, "entrada com aspa e comentário SQL (não deve passar)"),
    ("x' OR '1'='1", "x' OR '1'='1", False, "entrada que tenta alterar a lógica da consulta"),
]

for nome in ("app", "app_corrigido"):
    modulo = importlib.import_module(nome)
    modulo.criar_banco()
    print(f"\n=== {nome}.py ===")
    for user, senha, esperado, descricao in CASOS:
        obtido = modulo.autenticar(user, senha)
        status = "OK " if obtido == esperado else "FALHA"
        print(f"[{status}] {descricao}: autenticou={obtido} (esperado={esperado})")
