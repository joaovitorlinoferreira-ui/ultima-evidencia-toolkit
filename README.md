# Última Evidência — Ferramenta de Casos

Ferramenta de linha de comando em Python que ajuda na produção de conteúdo
para o canal de true crime **Última Evidência**. Ela automatiza duas partes
do processo de criação:

1. **Busca de casos**: varre feeds RSS de portais de notícia brasileiros e
   filtra automaticamente notícias relacionadas a crimes, desaparecimentos
   e investigações policiais, salvando tudo num banco local (CSV).
2. **Geração de roteiro**: transforma um caso (buscado automaticamente ou
   colado manualmente) num roteiro estruturado em 6 partes, pronto pra
   servir de base pro vídeo — com estimativa de tempo de narração.

## Por que esse projeto

Nasceu de uma necessidade real: organizar a produção de conteúdo do canal
de forma mais rápida e estruturada, sem depender de anotações soltas.

## Tecnologias usadas

- **Python 3**
- `feedparser` — leitura e parsing de feeds RSS
- `requests` — requisições HTTP
- `csv` — persistência simples de dados (banco de casos)
- Manipulação de arquivos e strings (slugify, formatação, regex)

## Estrutura do projeto

```
ultima_evidencia_toolkit/
├── main.py          # menu principal (CLI)
├── scraper.py        # busca e filtra notícias via RSS
├── storage.py         # salva/lê os casos num CSV local
├── roteiro.py          # gera o roteiro estruturado em .txt
├── requirements.txt
└── roteiros/            # pasta onde os roteiros gerados são salvos
```

## Como rodar

```bash
# 1. Instale as dependências
pip install -r requirements.txt

# 2. Rode o programa
python3 main.py
```

## Como usar

Ao rodar `main.py` você verá um menu:

```
1. Buscar casos novos
2. Listar casos salvos
3. Gerar roteiro a partir de um caso salvo
4. Gerar roteiro manual (colar texto)
5. Sair
```

- **Opção 1** busca notícias novas nos feeds configurados em `scraper.py`
  e salva as relevantes em `casos.csv`.
- **Opção 2** lista os casos já salvos, com status (novo / roteiro gerado).
- **Opção 3** pega um caso salvo e gera automaticamente um roteiro em
  `roteiros/AAAA-MM-DD_titulo-do-caso.txt`.
- **Opção 4** permite colar manualmente um caso (útil pra casos que vocês
  já conhecem e não vieram do feed).

## Roteiro gerado

Cada roteiro segue uma estrutura fixa pensada pro formato do canal:

1. Gancho / abertura
2. Introdução / contexto
3. Cronologia dos fatos
4. Reviravolta / ponto de tensão
5. Desfecho
6. Encerramento / CTA

Além disso, calcula uma estimativa de tempo de narração baseada na
quantidade de palavras do resumo (útil pra saber se o caso "rende"
um vídeo curto ou longo).

## Possíveis melhorias futuras

- Adicionar mais feeds RSS (outros portais regionais)
- Interface web simples (Flask) em vez de CLI
- Exportar roteiro direto em formato compatível com CapCut/Premiere
- Integração com IA para sugerir a cronologia automaticamente
