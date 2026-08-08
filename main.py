"""
main.py
Ferramenta de linha de comando pro canal Última Evidência.

Funcionalidades:
  1. Buscar casos novos (RSS de portais de notícia)
  2. Listar casos salvos
  3. Gerar roteiro a partir de um caso salvo
  4. Gerar roteiro manual (colando um texto)
  5. Sair

Como rodar:
    python3 main.py
"""

import sys
from scraper import buscar_casos
from storage import carregar_casos, salvar_casos, atualizar_status
from roteiro import gerar_roteiro


def linha():
    print("-" * 50)


def menu():
    print("\n=== ÚLTIMA EVIDÊNCIA — FERRAMENTA DE CASOS ===")
    print("1. Buscar casos novos")
    print("2. Listar casos salvos")
    print("3. Gerar roteiro a partir de um caso salvo")
    print("4. Gerar roteiro manual (colar texto)")
    print("5. Sair")
    return input("Escolha uma opção: ").strip()


def acao_buscar():
    print("\nBuscando casos nos feeds configurados...")
    casos, erros = buscar_casos()

    for erro in erros:
        print(f"[aviso] {erro}")

    if not casos:
        print("Nenhum caso novo encontrado (ou os feeds não responderam).")
        return

    adicionados = salvar_casos(casos)
    print(f"Encontrados {len(casos)} casos relevantes. {adicionados} são novos e foram salvos em casos.csv.")


def acao_listar():
    casos = carregar_casos()
    if not casos:
        print("\nNenhum caso salvo ainda. Use a opção 1 pra buscar.")
        return

    print(f"\n{len(casos)} caso(s) salvo(s):\n")
    for i, caso in enumerate(casos):
        linha()
        print(f"[{i}] {caso['titulo']}")
        print(f"    status: {caso.get('status', 'novo')} | publicado: {caso.get('data_publicacao', 'N/A')}")


def acao_gerar_de_salvo():
    casos = carregar_casos()
    if not casos:
        print("\nNenhum caso salvo. Busque casos primeiro (opção 1).")
        return

    acao_listar()
    try:
        indice = int(input("\nDigite o número do caso pra gerar o roteiro: ").strip())
        caso = casos[indice]
    except (ValueError, IndexError):
        print("Índice inválido.")
        return

    caminho = gerar_roteiro(
        titulo=caso["titulo"],
        resumo=caso.get("resumo", ""),
        link=caso.get("link", ""),
    )
    atualizar_status(indice, "roteiro gerado")
    print(f"\nRoteiro salvo em: {caminho}")


def acao_gerar_manual():
    titulo = input("\nTítulo do caso: ").strip()
    if not titulo:
        print("Título não pode ser vazio.")
        return

    print("Cole o resumo/detalhes do caso (Enter em branco pra terminar):")
    linhas = []
    while True:
        linha_texto = input()
        if linha_texto == "":
            break
        linhas.append(linha_texto)
    resumo = " ".join(linhas)

    caminho = gerar_roteiro(titulo=titulo, resumo=resumo)
    print(f"\nRoteiro salvo em: {caminho}")


def main():
    while True:
        opcao = menu()

        if opcao == "1":
            acao_buscar()
        elif opcao == "2":
            acao_listar()
        elif opcao == "3":
            acao_gerar_de_salvo()
        elif opcao == "4":
            acao_gerar_manual()
        elif opcao == "5":
            print("Falou! 👋")
            sys.exit(0)
        else:
            print("Opção inválida, tenta de novo.")


if __name__ == "__main__":
    main()
