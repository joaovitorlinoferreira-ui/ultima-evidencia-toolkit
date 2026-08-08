"""
scraper.py
Busca notícias em feeds RSS públicos e filtra por palavras-chave
relacionadas a true crime (crimes, desaparecimentos, casos policiais).

Por que RSS e não scraping de HTML puro?
- Feeds RSS têm estrutura padronizada (título, link, data, resumo),
  então o código quebra muito menos do que "quebrando" HTML na unha.
- É mais respeitoso com o site (é um formato feito pra ser consumido
  por programas).
"""

import feedparser
import re
from datetime import datetime

# Feeds RSS públicos de portais de notícia brasileiros.
# Pode adicionar outros feeds aqui na mesma lista.
FEEDS = [
    "https://g1.globo.com/rss/g1/",
    "https://g1.globo.com/rss/g1/sp/sao-paulo/",
    "https://g1.globo.com/rss/g1/pr/parana/",
]

# Palavras-chave que indicam que a notícia é relevante pro canal.
# Case-insensitive na hora de comparar.
PALAVRAS_CHAVE = [
    "assassinato", "homicídio", "crime", "criminoso", "polícia",
    "policial", "investigação", "suspeito", "desaparecid",
    "feminicídio", "sequestro", "vítima", "prisão", "condenado",
    "julgamento", "júri", "chacina", "serial killer", "caso"
]


def _contem_palavra_chave(texto: str) -> bool:
    """Verifica se o texto contém alguma palavra-chave de interesse."""
    texto_lower = texto.lower()
    return any(palavra in texto_lower for palavra in PALAVRAS_CHAVE)


def buscar_casos(feeds=None, limite_por_feed=30):
    """
    Busca notícias nos feeds RSS configurados e retorna apenas as que
    batem com as palavras-chave de true crime.

    Retorna uma lista de dicionários:
        {
            "titulo": str,
            "link": str,
            "resumo": str,
            "data_publicacao": str,
            "data_encontrado": str,
        }
    """
    feeds = feeds or FEEDS
    resultados = []
    erros = []

    for url_feed in feeds:
        try:
            feed = feedparser.parse(url_feed)

            # feedparser não levanta exceção em erro de rede/parsing,
            # ele guarda o problema em feed.bozo. Então checamos na mão.
            if feed.bozo and not feed.entries:
                erros.append(f"Não consegui ler o feed: {url_feed}")
                continue

            for entrada in feed.entries[:limite_por_feed]:
                titulo = getattr(entrada, "title", "")
                resumo = getattr(entrada, "summary", "")
                texto_completo = f"{titulo} {resumo}"

                if _contem_palavra_chave(texto_completo):
                    resultados.append({
                        "titulo": titulo.strip(),
                        "link": getattr(entrada, "link", ""),
                        "resumo": re.sub(r"<[^>]+>", "", resumo).strip(),
                        "data_publicacao": getattr(entrada, "published", "N/A"),
                        "data_encontrado": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    })
        except Exception as e:
            erros.append(f"Erro ao processar {url_feed}: {e}")

    # Remove duplicados (mesmo título aparecendo em feeds diferentes)
    vistos = set()
    unicos = []
    for r in resultados:
        if r["titulo"] not in vistos:
            vistos.add(r["titulo"])
            unicos.append(r)

    return unicos, erros
