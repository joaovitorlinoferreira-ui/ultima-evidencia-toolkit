"""
storage.py
Guarda os casos encontrados num arquivo CSV local, funcionando como
um "banco de dados" simples de casos pro canal Última Evidência.
"""

import csv
import os

ARQUIVO_CASOS = "casos.csv"
CAMPOS = ["titulo", "link", "resumo", "data_publicacao", "data_encontrado", "status"]


def _garantir_arquivo():
    """Cria o CSV com cabeçalho se ele ainda não existir."""
    if not os.path.exists(ARQUIVO_CASOS):
        with open(ARQUIVO_CASOS, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()


def carregar_casos():
    """Lê todos os casos salvos no CSV."""
    _garantir_arquivo()
    with open(ARQUIVO_CASOS, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def salvar_casos(novos_casos):
    """
    Adiciona novos casos ao CSV, evitando duplicar pelo título.
    Retorna quantos casos novos foram realmente adicionados.
    """
    _garantir_arquivo()
    existentes = carregar_casos()
    titulos_existentes = {c["titulo"] for c in existentes}

    adicionados = 0
    with open(ARQUIVO_CASOS, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        for caso in novos_casos:
            if caso["titulo"] in titulos_existentes:
                continue
            linha = {campo: caso.get(campo, "") for campo in CAMPOS}
            linha["status"] = "novo"
            writer.writerow(linha)
            adicionados += 1

    return adicionados


def atualizar_status(indice, novo_status):
    """Atualiza o status de um caso (ex: 'novo' -> 'usado no roteiro')."""
    casos = carregar_casos()
    if 0 <= indice < len(casos):
        casos[indice]["status"] = novo_status
        with open(ARQUIVO_CASOS, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()
            writer.writerows(casos)
        return True
    return False
